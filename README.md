<div align="center">

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Typesense](https://img.shields.io/badge/Typesense-D90429?style=for-the-badge&logo=typesense&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![uv](https://img.shields.io/badge/uv-DE5FE9?style=for-the-badge&logo=uv&logoColor=white)

# Hybrid Product Search — Production-Grade Engine

</div>

A highthroughput, low-latency **hybrid product search engine** built for **Quick Commerce** catalogs. It combines **lexical** and **semantic** retrieval to deliver accurate results across **Hinglish** and **typo-prone** user queries.

## Key Capabilities

- **Sub-Second Latency at Scale**: Optimized to search **10K+ Quick Commerce products** within sub-second response times.
- **High Throughput**: Architected to handle up to **1 lakh (100,000) searches per second**.
- **Hinglish & Typo-Tolerant Queries**: Handles transliterated Hinglish terms, phonetic variations, and common spelling mistakes seamlessly.
- **Lexical + Semantic Hybrid Search**: Blends exact/fuzzy keyword matching with dense semantic similarity for strong recall and relevance.

## Understanding Hybrid Search
![Hybrid Search](documentation/documentation-assets/Hybrid%20Search.png)

## Architecture Choice

### FastAPI as Backend

We use **FastAPI** as the API layer for the following reasons:

- **Async I/O & High Concurrency**: Built on Starlette and ASGI, enabling non-blocking request handling for high-throughput search traffic.
- **Type-Safe Validation**: Uses Pydantic for strict request/response schema validation and configuration management.
- **Developer Experience**: Provides automatic OpenAPI/Swagger documentation (`/docs`) and minimal boilerplate.

### Typesense as Search Engine

We chose **Typesense**, an open-source, in-memory search engine, as our search infrastructure for the following reasons:

- **In-Memory Architecture**: Typesense maintains its search indexes in RAM, enabling low latency retrieval and persists raw documents on disk for durability.
- **Native Hybrid Search**: Provides built in keyword and semantic search capabilities.
- **Integrated Rank Fusion**: Combines keyword based and vector based search results internally using configurable rank fusion.
- **Simplified Infrastructure**: Provides indexing, typo tolerance, filtering, faceting, vector retrieval, and search ranking through a unified API.
- **High Availability**: Supports distributed clustering through Raft consensus, with automatic data replication and leader failover.


