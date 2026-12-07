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

- **Sub-Second Latency at Scale**: Optimized to search **33K+ Quick Commerce products** within sub-second response times.
- **High Throughput**: Architected to handle up to **1 lakh (100,000) searches per second**.
- **Hinglish & Typo-Tolerant Queries**: Handles transliterated Hinglish terms, phonetic variations, and common spelling mistakes seamlessly.
- **Lexical + Semantic Hybrid Search**: Blends exact/fuzzy keyword matching with dense semantic similarity for strong recall and relevance.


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


## Typesense Pipeline

### Write Pipeline

![Typesense Write Pipeline](documentation/documentation-assets/Typesense%20Write%20Pipeline.png)

- **Embedding Model**: Configured with Typesense's built-in **`ts/all-MiniLM-L12-v2`** model — a lightweight, general-purpose sentence-transformer that generates 384-dimensional dense vector embeddings directly inside Typesense without requiring an external embedding service.
- **Core In-Memory Index Structures**:
  - **ART (Adaptive Radix Tree)**: Prefix-based in-memory tree used for ultra-fast lexical token lookups, prefix matching, and typo-tolerant fuzzy search.
  - **HNSW Graph (Hierarchical Navigable Small World)**: Multi-layer proximity graph used for fast approximate nearest-neighbor (ANN) vector similarity search.
  - **Numeric Trie**: Specialized trie structure for fast numeric range filtering and sorting (e.g., price, discount, rating).
  - **Facet Index**: Dedicated index for rapid aggregation and filtering across categorical attributes (e.g., brand, category, availability).

### Hybrid Search & Query Pipeline

![Typesense Hybrid Search](documentation/documentation-assets/Typesense%20Hyrbid%20Search.png)

- **Collections & Documents**: A **Collection** defines the product catalog schema (searchable fields, facetable attributes, numeric fields, and auto-embedding configuration). Each **Document** represents a single product SKU indexed into that collection.
- **Query & Rank Fusion**: At query time, Typesense executes **lexical search** (via ART) and **semantic vector search** (via HNSW) in parallel, then merges both result sets using **Rank Fusion** (configurable weighted scoring) to return a unified, relevance-ranked product list.

