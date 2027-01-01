package com.besafx.shopintent;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.EnumSource;
import org.junit.jupiter.params.provider.NullAndEmptySource;
import org.junit.jupiter.params.provider.ValueSource;

class AnswerParserTest {

    private final AnswerParser parser = new AnswerParser();

    @ParameterizedTest
    @EnumSource(Action.class)
    void acceptsEveryAction(Action action) {
        assertThat(parser.parse("{\"action\": \"" + action.label() + "\"}")).contains(action);
    }

    @Test
    void acceptsSpacesAround() {
        assertThat(parser.parse(" \n{\"action\":\"track\"}\n")).contains(Action.TRACK);
    }

    @ParameterizedTest
    @NullAndEmptySource
    @ValueSource(strings = {
            "track", "{\"action\": \"refund\"}", "{\"action\": \"TRACK\"}", "{\"action\": null}", "{\"action\": 1}", "{}", "[]",
            "{\"action\": \"track\", \"why\": \"late\"}", "{\"action\": \"track\"} done", "{\"action\": \"track\"}{\"action\": \"cancel\"}",
            "Sure: {\"action\": \"track\"}", "```json\n{\"action\": \"track\"}\n```", "{\"action\": \"tra"})
    void rejectsEverythingElse(String answer) {
        assertThat(parser.parse(answer)).isEmpty();
    }
}
