package com.besafx.shopintent;

/**
 * @param action            what the customer wants
 * @param needsConfirmation true when the shop must ask the customer before acting. The model sometimes
 *                          answers "cancel" for other messages, so a cancel is never done automatically.
 * @param fallback          true when the model's answer was unusable and ask_human was chosen for safety
 */
public record IntentResult(Action action, boolean needsConfirmation, boolean fallback) {

    static IntentResult of(Action action) {
        return new IntentResult(action, action == Action.CANCEL, false);
    }

    static IntentResult unusableAnswer() {
        return new IntentResult(Action.ASK_HUMAN, false, true);
    }
}
