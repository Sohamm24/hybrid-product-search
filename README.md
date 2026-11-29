# Hybrid Product Search — Production-Grade Engine

A highthroughput, low-latency **hybrid product search engine** built for **Quick Commerce** catalogs. It combines **lexical** and **semantic** retrieval to deliver accurate results across **Hinglish** and **typo-prone** user queries.

## Key Capabilities

- **Sub-Second Latency at Scale**: Optimized to search **33K+ Quick Commerce products** within sub-second response times.
- **High Throughput**: Architected to handle up to **1 lakh (100,000) searches per second**.
- **Hinglish & Typo-Tolerant Queries**: Handles transliterated Hinglish terms, phonetic variations, and common spelling mistakes seamlessly.
- **Lexical + Semantic Hybrid Search**: Blends exact/fuzzy keyword matching with dense semantic similarity for strong recall and relevance.

## Understanding Hybrid search

![Understanding Hybrid Search](documentation/assets/hybrid-search.png)

## Architecture Overview

We chose **Typesense**, an open-source, in-memory search engine, as our search infrastructure for the following reasons:

- **In-Memory Architecture**: Typesense maintains its search indexes in RAM, enabling low-latency retrieval while persisting raw documents on disk for durability.
- **Native Hybrid Search**: Provides built-in keyword and semantic search capabilities, eliminating the need to integrate and manage separate search and vector database systems.
- **Integrated Rank Fusion**: Combines keyword-based and vector-based search results internally using configurable rank fusion, removing the need for a separately implemented result-merging pipeline.
- **Simplified Infrastructure**: Provides indexing, typo tolerance, filtering, faceting, vector retrieval, and search ranking through a unified API.
- **High Availability**: Supports distributed clustering through Raft consensus, with automatic data replication and leader failover.
