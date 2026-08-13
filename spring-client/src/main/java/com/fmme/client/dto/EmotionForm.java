package com.fmme.client.dto;

import jakarta.validation.constraints.Max;
import jakarta.validation.constraints.Min;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;

public record EmotionForm(
        @NotBlank @Size(min = 2, max = 50) String label,
        @Min(0) @Max(100) Integer intensity
) {
}
