package com.besafx.shopintent;

import jakarta.validation.Valid;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.http.HttpStatus;
import org.springframework.http.ProblemDetail;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class IntentController {

    private static final Logger log = LoggerFactory.getLogger(IntentController.class);

    /** 1,000 characters leaves enough room for the long prompt in the model's 2,048-token window. */
    public record IntentRequest(@NotBlank @Size(max = 1000) String text) {
    }

    private final IntentClassifier classifier;

    public IntentController(IntentClassifier classifier) {
        this.classifier = classifier;
    }

    @PostMapping("/api/intents")
    public IntentResult classify(@Valid @RequestBody IntentRequest request) {
        return classifier.classify(request.text());
    }

    @ExceptionHandler
    ProblemDetail modelUnavailable(ModelUnavailableException e) {
        log.error("Model call failed: {}", String.valueOf(e.getCause()));
        return ProblemDetail.forStatusAndDetail(HttpStatus.SERVICE_UNAVAILABLE, "The intent model is not available. Try again later.");
    }
}
