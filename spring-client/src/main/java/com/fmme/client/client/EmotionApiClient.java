package com.fmme.client.client;

import com.fmme.client.dto.EmotionForm;
import com.fmme.client.dto.EmotionResponse;

import java.util.List;

public interface EmotionApiClient {
    EmotionResponse createEmotion(EmotionForm request);

    List<EmotionResponse> listEmotions();
}
