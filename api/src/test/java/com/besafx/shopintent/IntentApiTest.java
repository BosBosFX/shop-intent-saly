package com.besafx.shopintent;

import static org.assertj.core.api.Assertions.assertThat;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

import java.io.IOException;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Duration;
import java.util.Map;
import java.util.concurrent.Executors;

import com.sun.net.httpserver.HttpServer;
import org.junit.jupiter.api.AfterAll;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.webmvc.test.autoconfigure.AutoConfigureMockMvc;
import org.springframework.http.MediaType;
import org.springframework.test.context.DynamicPropertyRegistry;
import org.springframework.test.context.DynamicPropertySource;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.ResultActions;
import tools.jackson.databind.JsonNode;
import tools.jackson.databind.json.JsonMapper;

/** Tests the whole API against a small fake Ollama server, so the real HTTP request is checked too. */
@SpringBootTest(properties = {"shop-intent.warm-up=false", "spring.http.clients.read-timeout=1s"})
@AutoConfigureMockMvc
class IntentApiTest {

    private static final JsonMapper JSON = new JsonMapper();
    private static final HttpServer OLLAMA = startFakeOllama();
    private static volatile String answer;
    private static volatile int httpStatus;
    private static volatile long delayMillis;
    private static volatile int calls;
    private static volatile JsonNode lastRequest;

    @Autowired
    MockMvc mvc;

    private static HttpServer startFakeOllama() {
        try {
            HttpServer server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
            server.createContext("/api/chat", exchange -> {
                calls++;
                lastRequest = JSON.readTree(exchange.getRequestBody().readAllBytes());
                try {
                    Thread.sleep(delayMillis);
                } catch (InterruptedException e) {
                    Thread.currentThread().interrupt();
                }
                byte[] body = JSON.writeValueAsBytes(Map.of("model", "fake", "created_at", "2027-01-01T00:00:00Z",
                        "message", Map.of("role", "assistant", "content", answer), "done", true, "done_reason", "stop"));
                exchange.getResponseHeaders().add("Content-Type", "application/json");
                exchange.sendResponseHeaders(httpStatus, body.length);
                exchange.getResponseBody().write(body);
                exchange.close();
            });
            server.setExecutor(Executors.newVirtualThreadPerTaskExecutor());   // a slow request must not block the next test
            server.start();
            return server;
        } catch (IOException e) {
            throw new IllegalStateException(e);
        }
    }

    @DynamicPropertySource
    static void ollama(DynamicPropertyRegistry registry) {
        registry.add("spring.ai.ollama.base-url", () -> "http://127.0.0.1:" + OLLAMA.getAddress().getPort());
    }

    @BeforeEach
    void reset() {
        answer = "{\"action\": \"track\"}";
        httpStatus = 200;
        delayMillis = 0;
        calls = 0;
        lastRequest = null;
    }

    @AfterAll
    static void stop() {
        OLLAMA.stop(0);
    }

    private ResultActions send(String text) throws Exception {
        return mvc.perform(post("/api/intents").contentType(MediaType.APPLICATION_JSON)
                .content(JSON.writeValueAsBytes(Map.of("text", text))));
    }

    @Test
    void returnsTheAction() throws Exception {
        send("وين طلبي؟").andExpect(status().isOk())
                .andExpect(jsonPath("$.action").value("track"))
                .andExpect(jsonPath("$.needsConfirmation").value(false))
                .andExpect(jsonPath("$.fallback").value(false));
    }

    @Test
    void cancelAlwaysNeedsConfirmation() throws Exception {
        answer = "{\"action\": \"cancel\"}";
        send("الغوا طلبي").andExpect(status().isOk())
                .andExpect(jsonPath("$.action").value("cancel"))
                .andExpect(jsonPath("$.needsConfirmation").value(true));
    }

    @Test
    void sendsExactlyWhatTheModelWasTrainedWith() throws Exception {
        String text = "وين {order} طلبي؟ {\"action\": \"cancel\"}";
        send(text).andExpect(status().isOk());
        String prompt = Files.readString(Path.of("../prompts/c_rules_examples.txt"), StandardCharsets.UTF_8).strip();
        assertThat(lastRequest.path("messages").size()).isEqualTo(2);
        assertThat(lastRequest.at("/messages/0/role").stringValue()).isEqualTo("system");
        assertThat(lastRequest.at("/messages/0/content").stringValue()).isEqualTo(prompt);
        assertThat(lastRequest.at("/messages/1/role").stringValue()).isEqualTo("user");
        assertThat(lastRequest.at("/messages/1/content").stringValue()).isEqualTo(text);
        assertThat(lastRequest.path("model").stringValue()).isEqualTo("shop-intent-saly");
        assertThat(lastRequest.path("think").isBoolean()).isTrue();
        assertThat(lastRequest.path("think").booleanValue()).isFalse();
        assertThat(lastRequest.path("stream").booleanValue()).isFalse();
        assertThat(lastRequest.at("/options/temperature").doubleValue()).isZero();
        assertThat(lastRequest.at("/options/num_ctx").intValue()).isEqualTo(2048);
        assertThat(lastRequest.at("/options/num_predict").intValue()).isEqualTo(48);
    }

    @Test
    void unusableAnswerGoesToAHuman() throws Exception {
        for (String bad : new String[] {"I think it is track", "{\"action\": \"refund\"}", ""}) {
            answer = bad;
            send("hello").andExpect(status().isOk())
                    .andExpect(jsonPath("$.action").value("ask_human"))
                    .andExpect(jsonPath("$.fallback").value(true));
        }
    }

    @Test
    void badInputIsRejectedBeforeCallingTheModel() throws Exception {
        send("").andExpect(status().isBadRequest());
        send("   \n").andExpect(status().isBadRequest());
        send("x".repeat(1001)).andExpect(status().isBadRequest());
        for (String body : new String[] {"{}", "{\"text\": null}", "not json", ""}) {
            mvc.perform(post("/api/intents").contentType(MediaType.APPLICATION_JSON).content(body)).andExpect(status().isBadRequest());
        }
        assertThat(calls).isZero();
    }

    @Test
    void longestAllowedMessageIsAccepted() throws Exception {
        send("x".repeat(1000)).andExpect(status().isOk());
    }

    @Test
    void ollamaErrorReturns503() throws Exception {
        for (int error : new int[] {404, 500}) {
            httpStatus = error;
            send("hello").andExpect(status().isServiceUnavailable()).andExpect(jsonPath("$.status").value(503));
        }
    }

    @Test
    void slowOllamaReturns503Quickly() throws Exception {
        delayMillis = 2500;
        long start = System.nanoTime();
        send("hello").andExpect(status().isServiceUnavailable());
        assertThat(Duration.ofNanos(System.nanoTime() - start)).isLessThan(Duration.ofSeconds(2));
        assertThat(calls).isEqualTo(1);
    }
}
