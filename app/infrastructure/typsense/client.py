from app.config.settings import settings
import asyncio
import typesense


def create_typesnese_client() -> typesense.AsyncClient:
    return typesense.AsyncClient({
        "api_key": settings.TYPESENSE_API_KEY,
        "nodes": [{"host": settings.TYPESENSE_HOST, "port": settings.TYPESENSE_PORT, "protocol": "http"}],
        "connection_timeout_seconds": 60,
    }) 
