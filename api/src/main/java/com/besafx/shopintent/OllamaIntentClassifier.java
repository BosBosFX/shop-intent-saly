package com.besafx.shopintent;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.util.List;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.ai.chat.messages.SystemMessage;
import org.springframework.ai.chat.messages.UserMessage;
import org.springframework.ai.chat.model.ChatModel;
import org.springframework.ai.chat.model.ChatResponse;
import org.springframework.ai.chat.prompt.Prompt;
import org.springframework.ai.ollama.api.OllamaChatOptions;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.core.io.Resource;
import org.springframework.stereotype.Service;

@Service
public class OllamaIntentClassifier implements IntentClassifier {

    private static final Logger log = LoggerFactory.getLogger(OllamaIntentClassifier.class);

    private final ChatModel chatModel;
    private final AnswerParser parser;
    private final String systemPrompt;
    private final OllamaChatOptions options;

    public OllamaIntentClassifier(ChatModel chatModel, AnswerParser parser,
                                  @Value("classpath:prompts/c_rules_examples.txt") Resource prompt,
                                  @Value("${spring.ai.ollama.chat.model}") String model) throws IOException {
        this.chatModel = chatModel;
        this.parser = parser;
        this.systemPrompt = prompt.getContentAsString(StandardCharsets.UTF_8).strip();
        // Same settings as scripts/evaluate.py, so the measured accuracy applies here too.
        this.options = OllamaChatOptions.builder()
                .model(model)
                .temperature(0.0)
                .seed(0)
                .numCtx(2048)
                .numPredict(48)
                .numThread(4)
                .keepAlive("10m")
                .disableThinking()   // without this, Qwen can leave the answer empty
                .build();
    }

    @Override
    public IntentResult classify(String text) {
        // Plain messages, not ChatClient templates: the prompt and the customer's text may contain { and }.
        Prompt prompt = new Prompt(List.of(new SystemMessage(systemPrompt), new UserMessage(text)), options);
        ChatResponse response;
        long start = System.nanoTime();
        try {
            response = chatModel.call(prompt);
        } catch (RuntimeException e) {
            throw new ModelUnavailableException(e);
        }
        String answer = response == null || response.getResult() == null ? null : response.getResult().getOutput().getText();
        IntentResult result = parser.parse(answer).map(IntentResult::of).orElseGet(IntentResult::unusableAnswer);
        long millis = (System.nanoTime() - start) / 1_000_000;
        log.info("action={} fallback={} time={}ms", result.action().label(), result.fallback(), millis);
        // Customer messages may be private, so the text is logged only when DEBUG is switched on for testing.
        log.debug("message=[{}] model answer=[{}]", text, answer);
        return result;
    }
}
