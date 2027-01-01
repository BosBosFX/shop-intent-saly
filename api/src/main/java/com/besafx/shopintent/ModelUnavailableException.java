package com.besafx.shopintent;

public class ModelUnavailableException extends RuntimeException {

    public ModelUnavailableException(Throwable cause) {
        super("The intent model is not available", cause);
    }
}
