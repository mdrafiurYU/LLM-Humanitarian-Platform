from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.main import router as api_router
from app.db.database import engine, Base, enable_vector_extension

# Create database tables
Base.metadata.create_all(bind=engine)
enable_vector_extension()

app = FastAPI(
    title="Humanitarian Needs Assessment AI Platform",
    description="LLM-powered platform for analyzing humanitarian crisis data",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React app
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "Humanitarian Needs Assessment AI Platform"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
