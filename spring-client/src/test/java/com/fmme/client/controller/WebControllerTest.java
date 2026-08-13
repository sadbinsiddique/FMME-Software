package com.fmme.client.controller;

import com.fmme.client.dto.EmotionForm;
import com.fmme.client.service.EmotionService;
import org.junit.jupiter.api.Test;
import org.mockito.ArgumentMatchers;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.WebMvcTest;
import org.springframework.boot.test.mock.mockito.MockBean;
import org.springframework.test.web.servlet.MockMvc;

import java.util.List;

import static org.mockito.Mockito.never;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.model;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.view;

@WebMvcTest(WebController.class)
class WebControllerTest {

    @Autowired
    private MockMvc mockMvc;

    @MockBean
    private EmotionService emotionService;

    @Test
    void shouldRejectOutOfRangeIntensity() throws Exception {
        when(emotionService.getEmotions()).thenReturn(List.of());

        mockMvc.perform(post("/emotions")
                        .param("label", "Happy")
                        .param("intensity", "101"))
                .andExpect(status().isOk())
                .andExpect(model().attributeHasFieldErrors("emotionForm", "intensity"))
                .andExpect(view().name("index"));

        verify(emotionService, never()).createEmotion(ArgumentMatchers.any(EmotionForm.class));
    }
}
