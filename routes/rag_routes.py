import os
import shutil
from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from pydantic import BaseModel
from backend.auth import get_current_user
from rag_logics.rag import ingest_pdf, query_rag

router = APIRouter()

# Temporary folder to save uploaded PDFs before processing
UPLOAD_DIR = "./uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


# --- Schemas ---

class QueryRequest(BaseModel):
    question: str


# --- Routes ---

@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    current_user=Depends(get_current_user),
):
    """
    Upload a PDF document. It will be processed and stored in the
    current user's isolated vector store.
    """
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")

    # Save file temporarily
    file_path = os.path.join(UPLOAD_DIR, f"{current_user['tenant_id']}_{file.filename}")
    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    # Ingest into ChromaDB under this tenant's collection
    num_chunks = ingest_pdf(file_path, current_user["tenant_id"])

    # Clean up the temp file
    os.remove(file_path)

    return {
        "message": f"'{file.filename}' uploaded and indexed successfully",
        "chunks_stored": num_chunks,
    }


@router.post("/query")
async def query_document(
    body: QueryRequest,
    current_user=Depends(get_current_user),
):
    """
    Ask a question. Retrieves relevant context from the current user's
    documents only — completely isolated from other tenants.
    """
    answer = query_rag(body.question, current_user["tenant_id"])
    return {
        "question": body.question,
        "answer": answer,
    }
