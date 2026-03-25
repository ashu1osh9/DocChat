import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

# Persistent directory where ChromaDB stores all tenant vector collections
CHROMA_DIR = "./docchat_chroma_store"

# HuggingFace embedding model (runs locally, no API key needed)
# Downloads on first use (~90MB)
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")


def get_vector_store(tenant_id: str) -> Chroma:
    """
    Returns a ChromaDB collection scoped to the given tenant.
    Each tenant has their own isolated collection — data never mixes.
    """
    return Chroma(
        collection_name=f"tenant_{tenant_id}",
        embedding_function=embeddings,
        persist_directory=CHROMA_DIR,
    )


def ingest_pdf(file_path: str, tenant_id: str) -> int:
    """
    Load a PDF, split into chunks, embed, and store in the tenant's vector store.
    Returns the number of chunks stored.
    """
    # Load PDF pages
    loader = PyPDFLoader(file_path)
    documents = loader.load()

    # Split into overlapping chunks for better context retrieval
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
    )
    chunks = splitter.split_documents(documents)

    # Store in this tenant's ChromaDB collection
    vector_store = get_vector_store(tenant_id)
    vector_store.add_documents(chunks)

    return len(chunks)


def query_rag(question: str, tenant_id: str, top_k: int = 4) -> str:
    """
    Retrieve the most relevant chunks for the question from the tenant's
    vector store and return them as a combined context string.

    NOTE: This returns raw retrieved context.
    You can plug in any LLM here later (OpenAI, Ollama, Gemini, etc.)
    to generate a proper answer from this context.
    """
    vector_store = get_vector_store(tenant_id)
    retriever = vector_store.as_retriever(search_kwargs={"k": top_k})
    docs = retriever.invoke(question)

    if not docs:
        return "No relevant information found in your documents."

    # Combine retrieved chunks into a single response
    context = "\n\n---\n\n".join([doc.page_content for doc in docs])
    return context
