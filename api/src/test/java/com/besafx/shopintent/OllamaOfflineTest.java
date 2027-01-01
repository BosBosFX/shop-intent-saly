package com.besafx.shopintent;

import static org.assertj.core.api.Assertions.assertThat;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

import java.time.Duration;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.webmvc.test.autoconfigure.AutoConfigureMockMvc;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;

/** The application starts without Ollama (warm-up is on here) and answers 503 quickly. */
@SpringBootTest(properties = "spring.ai.ollama.base-url=http://127.0.0.1:1")
@AutoConfigureMockMvc
class OllamaOfflineTest {

    @Autowired
    MockMvc mvc;

    @Test
    void returns503WithoutALongWait() throws Exception {
        long start = System.nanoTime();
        mvc.perform(post("/api/intents").contentType(MediaType.APPLICATION_JSON).content("{\"text\": \"hello\"}"))
                .andExpect(status().isServiceUnavailable())
                .andExpect(jsonPath("$.detail").value("The intent model is not available. Try again later."));
        assertThat(Duration.ofNanos(System.nanoTime() - start)).isLessThan(Duration.ofSeconds(5));
    }
}
