# Typesense Integration

![Typesense Working](documentation-assets/Typsense%20Working.png)

## Core Concepts

1. **Documents**: Every record you index (e.g., a product SKU with title, brand, category, price, and description) is called a **Document**.
2. **Collections**: A group of documents with similar fields is called a **Collection** — roughly equivalent to a table in a relational database, defined by a schema.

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

![Typesense Hybrid Search](documentation/documentation-assets/Typesense%20Hybrid%20Search.png)

- **Collections & Documents**: A **Collection** defines the product catalog schema (searchable fields, facetable attributes, numeric fields, and auto-embedding configuration). Each **Document** represents a single product SKU indexed into that collection.
- **Query & Rank Fusion**: At query time, Typesense executes **lexical search** (via ART) and **semantic vector search** (via HNSW) in parallel, then merges both result sets using **Rank Fusion** (configurable weighted scoring) to return a unified, relevance-ranked product list.


## How Typesense Works in This Project

- **In-Memory Indexing**: Typesense keeps its search indexes (ART for lexical search, HNSW for vector search, Numeric Trie for ranges, and Facet Index for filtering) in RAM for sub-second latency while persisting raw documents on disk.
- **Auto-Embeddings**: Using a built-in model (e.g., `ts/all-MiniLM-L12-v2`), Typesense automatically generates vector embeddings from product text fields during indexing and querying.
- **Hybrid Search**: Queries run lexical and semantic vector search in parallel and merge results via Typesense's built-in **Rank Fusion**.
- **Local / Docker Setup**: Typesense runs as a service in `docker-compose.yml` on port `8108` (service hostname `typesense` inside Docker, `localhost` when running locally).
