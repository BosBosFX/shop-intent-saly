package com.besafx.shopintent;

import java.util.Optional;

import org.springframework.stereotype.Component;
import tools.jackson.core.JacksonException;
import tools.jackson.databind.DeserializationFeature;
import tools.jackson.databind.JsonNode;
import tools.jackson.databind.json.JsonMapper;

/** Same strict rule as scripts/evaluate.py: the whole answer must be {"action": "one allowed action"}. */
@Component
public class AnswerParser {

    private final JsonMapper json = JsonMapper.builder().enable(DeserializationFeature.FAIL_ON_TRAILING_TOKENS).build();

    public Optional<Action> parse(String answer) {
        if (answer == null || answer.isBlank()) {
            return Optional.empty();
        }
        try {
            JsonNode node = json.readTree(answer);
            if (!node.isObject() || node.size() != 1 || !node.path("action").isString()) {
                return Optional.empty();
            }
            return Action.fromLabel(node.get("action").stringValue());
        } catch (JacksonException e) {
            return Optional.empty();
        }
    }
}
