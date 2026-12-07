# Typesense Integration

![Typesense Working](documentation-assets/Typsense%20Working.png)

## Core Concepts

1. **Documents**: Every record you index (e.g., a product SKU with title, brand, category, price, and description) is called a **Document**.
2. **Collections**: A group of documents with similar fields is called a **Collection** — roughly equivalent to a table in a relational database, defined by a schema.

## How Typesense Works in This Project

- **In-Memory Indexing**: Typesense keeps its search indexes (ART for lexical search, HNSW for vector search, Numeric Trie for ranges, and Facet Index for filtering) in RAM for sub-second latency while persisting raw documents on disk.
- **Auto-Embeddings**: Using a built-in model (e.g., `ts/all-MiniLM-L12-v2`), Typesense automatically generates vector embeddings from product text fields during indexing and querying.
- **Hybrid Search**: Queries run lexical and semantic vector search in parallel and merge results via Typesense's built-in **Rank Fusion**.
- **Local / Docker Setup**: Typesense runs as a service in `docker-compose.yml` on port `8108` (service hostname `typesense` inside Docker, `localhost` when running locally).
