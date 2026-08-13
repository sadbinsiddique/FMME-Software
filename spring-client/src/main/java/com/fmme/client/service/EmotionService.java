package com.fmme.client.service;

import com.fmme.client.client.EmotionApiClient;
import com.fmme.client.dto.EmotionForm;
import com.fmme.client.dto.EmotionResponse;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class EmotionService {
    private final EmotionApiClient emotionApiClient;

    public EmotionService(EmotionApiClient emotionApiClient) {
        this.emotionApiClient = emotionApiClient;
    }

    public EmotionResponse createEmotion(EmotionForm form) {
        return emotionApiClient.createEmotion(form);
    }

    public List<EmotionResponse> getEmotions() {
        return emotionApiClient.listEmotions();
    }
}
