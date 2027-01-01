package com.besafx.shopintent;

import static org.assertj.core.api.Assertions.assertThat;

import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;

import org.junit.jupiter.api.Tag;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import tools.jackson.databind.JsonNode;
import tools.jackson.databind.json.JsonMapper;

/**
 * Needs Ollama with the real model. Run: mvn test -Preal-model
 * Java must give the same answers as the Python evaluation, mistakes included.
 */
@Tag("real-model")
@SpringBootTest(properties = "shop-intent.warm-up=false")
class RealModelTest {

    @Autowired
    IntentClassifier classifier;

    @Test
    void givesTheSameAnswersAsThePythonEvaluation() throws Exception {
        JsonMapper json = new JsonMapper();
        List<String> different = new ArrayList<>();
        List<String> lines = Files.readAllLines(Path.of("../results/tuned_val_q5_k_m.predictions.jsonl")).subList(0, 50);
        for (String line : lines) {
            JsonNode row = json.readTree(line);
            IntentResult result = classifier.classify(row.get("text").stringValue());
            if (result.fallback() || !result.action().label().equals(row.get("predicted").stringValue())) {
                different.add(row.get("id").stringValue() + ": Python " + row.get("predicted").stringValue() + ", Java " + result);
            }
        }
        assertThat(different).isEmpty();
    }
}
