package com.fmme.client.config;

import org.springframework.boot.context.properties.ConfigurationProperties;

@ConfigurationProperties(prefix = "fmme.fastapi")
public record AppProperties(String baseUrl) {
}
