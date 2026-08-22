package com.example.memory.config;
import org.springframework.boot.context.properties.ConfigurationProperties;
@ConfigurationProperties(prefix="memory") public class MemoryProperties { public Retrieval retrieval=new Retrieval(); public Embedding embedding=new Embedding(); public static class Retrieval { public int topK=8; public double semanticWeight=.55, lexicalWeight=.20, confidenceWeight=.10, importanceWeight=.10, recencyWeight=.05; } public static class Embedding { public String provider="mock",baseUrl="",apiKey="",model="text-embedding-3-small"; } }
