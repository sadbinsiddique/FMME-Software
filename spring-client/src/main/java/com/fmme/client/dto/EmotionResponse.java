package com.fmme.client.dto;

import java.time.OffsetDateTime;

public record EmotionResponse(
        Integer id,
        String label,
        Integer intensity,
        OffsetDateTime created_at
) {
}
