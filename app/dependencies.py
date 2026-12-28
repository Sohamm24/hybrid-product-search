from fastapi import Request
import typesense

def get_typesense(request: Request) -> typesense.AsyncClient:
    return request.app.state.typesense