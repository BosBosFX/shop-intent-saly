package com.besafx.shopintent;

/** Hides which model is used, so it can be replaced without changing the rest of the application. */
public interface IntentClassifier {

    /** @throws ModelUnavailableException when the model cannot be reached */
    IntentResult classify(String text);
}
