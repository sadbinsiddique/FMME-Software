package com.fmme.client.client;

import com.fmme.client.dto.EmotionForm;
import com.fmme.client.dto.EmotionResponse;
import org.springframework.core.ParameterizedTypeReference;
import org.springframework.stereotype.Component;
import org.springframework.web.client.RestClient;

import java.util.List;
import java.util.Objects;

@Component
public class FastApiEmotionClient implements EmotionApiClient {
    private static final ParameterizedTypeReference<List<EmotionResponse>> EMOTIONS_RESPONSE =
            new ParameterizedTypeReference<>() {
            };

    private final RestClient restClient;

    public FastApiEmotionClient(RestClient restClient) {
        this.restClient = restClient;
    }

    @Override
    public EmotionResponse createEmotion(EmotionForm request) {
        return Objects.requireNonNull(restClient.post()
                .uri("/emotions")
                .body(request)
                .retrieve()
                .body(EmotionResponse.class));
    }

    @Override
    public List<EmotionResponse> listEmotions() {
        List<EmotionResponse> response = restClient.get()
                .uri("/emotions")
                .retrieve()
                .body(EMOTIONS_RESPONSE);
        return response == null ? List.of() : response;
    }
}
