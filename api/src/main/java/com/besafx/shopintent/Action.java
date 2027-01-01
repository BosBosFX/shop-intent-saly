package com.besafx.shopintent;

import java.util.Optional;

import com.fasterxml.jackson.annotation.JsonValue;

/** The five actions the model was trained on. */
public enum Action {
    ORDER("order"), CANCEL("cancel"), TRACK("track"), ASK_HUMAN("ask_human"), OTHER("other");

    private final String label;

    Action(String label) {
        this.label = label;
    }

    @JsonValue
    public String label() {
        return label;
    }

    public static Optional<Action> fromLabel(String label) {
        for (Action action : values()) {
            if (action.label.equals(label)) {
                return Optional.of(action);
            }
        }
        return Optional.empty();
    }
}
