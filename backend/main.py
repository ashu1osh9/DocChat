from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
from backend.database import database, engine, metadata
from routes.auth_routes import router as auth_router
from routes.rag_routes import router as rag_router

# Create all DB tables on startup (in Supabase)
metadata.create_all(engine)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await database.connect()
    yield
    await database.disconnect()


app = FastAPI(title="DocChat", lifespan=lifespan)

# Serve static files (CSS)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Include routers
app.include_router(auth_router, prefix="/auth", tags=["Auth"])
app.include_router(rag_router, prefix="/rag", tags=["RAG"])


@app.get("/")
async def root():
    return {"message": "DocChat API is running. Visit /docs for API reference."}
