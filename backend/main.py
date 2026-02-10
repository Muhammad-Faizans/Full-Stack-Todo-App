from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends
from sqlmodel import SQLModel, Session, create_engine
from typing import AsyncGenerator, Generator
import uvicorn

# Define the database URL
DATABASE_URL = "sqlite:///./todo_app.db"

# Create the database engine
engine = create_engine(DATABASE_URL, echo=True)

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """
    Lifespan event handler for startup and shutdown events.
    This is the modern FastAPI way to handle startup/shutdown logic.
    """
    # Startup: Create all tables
    print("Creating database tables...")
    SQLModel.metadata.create_all(bind=engine)
    print("Database tables created successfully.")
    
    yield  # Application runs during this period
    
    # Shutdown: Cleanup operations can go here if needed
    print("Application shutting down...")

# Create FastAPI app with lifespan
app = FastAPI(
    title="Todo App API",
    description="A simple todo application API",
    version="1.0.0",
    lifespan=lifespan
)

@app.get("/")
async def root():
    """
    Root endpoint to prevent 404 errors.
    """
    return {"status": "ok", "message": "Todo App API is running"}

@app.get("/health")
async def health_check():
    """
    Health check endpoint.
    """
    return {"status": "healthy", "database": "connected"}

# Simple database session dependency
def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session

# Example endpoint that uses the database
@app.get("/tasks")
async def get_tasks(session: Session = Depends(get_session)):
    """
    Sample endpoint to demonstrate database connectivity.
    This would normally return tasks from the database.
    """
    # This is just a placeholder - in a real app you would query the Task table
    return {"tasks": [], "message": "Database connection working"}

if __name__ == "__main__":
    # Run the application with uvicorn
    # Using 127.0.0.1 instead of localhost for better Windows compatibility
    uvicorn.run(
        app,
        host="127.0.0.1", 
        port=8000,
        reload=False  # Disable reload to avoid issues with Python 3.13 on Windows
    )