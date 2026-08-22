package com.example.memory.config;
import com.example.memory.embedding.*; import org.springframework.boot.context.properties.EnableConfigurationProperties; import org.springframework.context.annotation.*;
@Configuration @EnableConfigurationProperties(MemoryProperties.class) public class Config { @Bean EmbeddingService embeddingService(MemoryProperties p) { return "openai-compatible".equalsIgnoreCase(p.embedding.provider) ? new OpenAICompatibleEmbeddingService(p.embedding) : new MockEmbeddingService(); } }
