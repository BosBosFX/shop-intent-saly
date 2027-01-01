package com.besafx.shopintent;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.boot.context.event.ApplicationReadyEvent;
import org.springframework.context.event.EventListener;
import org.springframework.stereotype.Component;

/** Sends one message in the background at startup. The application still starts if Ollama is off. */
@Component
@ConditionalOnProperty("shop-intent.warm-up")
public class ModelWarmUp {

    private static final Logger log = LoggerFactory.getLogger(ModelWarmUp.class);

    private final IntentClassifier classifier;

    public ModelWarmUp(IntentClassifier classifier) {
        this.classifier = classifier;
    }

    @EventListener(ApplicationReadyEvent.class)
    public void warmUp() {
        Thread.ofVirtual().name("model-warm-up").start(() -> {
            try {
                classifier.classify("hi");
                log.info("The model is ready");
            } catch (ModelUnavailableException e) {
                log.warn("The model is not available yet. Is Ollama running?");
            }
        });
    }
}
