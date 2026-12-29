from app.infrastructure.postgress.client import close_db
from app.infrastructure.typsense.client import create_typesnese_client
import logging
import app.config.logging 
from app.router.router import api_router
from app.config.settings import settings
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI

logger = logging.getLogger(__name__)

# to handle async yeild generator
@asynccontextmanager
async def lifespan(app: FastAPI):
     # startup operations - opening connections and services
     app.state.typesense = create_typesnese_client()
        
     logger.info("SERVER STARTING")

     # application starrs running forever 
     yield 

     # shutdown operations - closing connections and services    
     logger.info("SERVER SHUTTING DOWN")
     await close_db()

app = FastAPI(
    title=settings.PROJECT_NAME,
    version="1.0.0",
    lifespan=lifespan
)

# CORS(Cross Origin Resource Sharing) Allows which browser frontend can connect to our backed
# It does not protects agains cURL, Postman and Scripts
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGIN, 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    api_router,
    prefix="/api"
)

@app.get("/health")
async def health_check():
    return {"status":"healthy"}