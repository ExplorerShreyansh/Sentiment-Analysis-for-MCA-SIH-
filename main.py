from fastapi import FastAPI

from .routes import users, comments, file_upload, analysis
from .database import Base, engine
from fastapi.middleware.cors import CORSMiddleware

# Create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="MCA Sentiment Analysis API",
    description="APIs for sentiment, emotion, and comment analysis",
    version="1.0.0")

# Define allowed origins (update with your frontend URL in production)
origins = [
    "http://localhost:3000",  # React/Vue dev server
    "http://127.0.0.1:3000",
    "http://localhost:9002",  # React/Vue dev server
    "http://127.0.0.1:9002"
]
# Add CORS middleware globally
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,          # or ["*"] for all
    allow_credentials=True,
    allow_methods=["*"],            # GET, POST, PUT, DELETE, OPTIONS
    allow_headers=["*"],            # Accepts any headers
)
# Include routers
app.include_router(users.router)
app.include_router(comments.router)
app.include_router(file_upload.router)
app.include_router(analysis.router)

@app.get("/")
def root():
    return {"message": "MCA Sentiment Analysis API is running 🚀"}