# 💬 DocChat

> **DocChat is an AI-powered app where users can upload their PDF documents and ask questions from them — with each user's data kept completely private and separate.**

---

## 🚀 Features

- 🔐 **User Authentication** — Register & login with JWT-based secure auth
- 📄 **PDF Upload** — Upload any PDF and it gets automatically indexed
- 🤖 **AI Question Answering** — Ask questions and get answers from your documents
- 🏢 **Multi-Tenant** — Every user's data is 100% isolated from others
- ☁️ **Cloud Database** — Powered by Supabase (PostgreSQL)
- 🧠 **Local Embeddings** — Uses HuggingFace `all-MiniLM-L6-v2` (no API key needed)

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | FastAPI |
| Database | Supabase (PostgreSQL) |
| Vector Store | ChromaDB |
| Embeddings | HuggingFace (all-MiniLM-L6-v2) |
| Auth | JWT + Bcrypt |
| PDF Processing | PyPDF + LangChain |
| Frontend | HTML + CSS (Jinja2 Templates) |

---

## 📁 Project Structure

```
DocChat/
├── backend/
│   ├── __init__.py
│   ├── main.py          # FastAPI app entry point
│   ├── database.py      # Supabase DB connection
│   ├── models.py        # SQLAlchemy table definitions
│   └── auth.py          # JWT auth logic
├── rag_logics/
│   ├── __init__.py
│   └── rag.py           # RAG pipeline (embed, store, query)
├── routes/
│   ├── __init__.py
│   ├── auth_routes.py   # Register / Login endpoints
│   └── rag_routes.py    # Upload / Query endpoints
├── static/css/
│   └── style.css        # Frontend styles
├── templates/
│   ├── index.html       # Landing page
│   ├── login.html       # Login page
│   └── dashboard.html   # Main app page
├── .env                 # Environment variables (never commit this!)
├── .gitignore
└── requirements.txt
```

---

## ⚙️ Setup & Installation

### 1. Clone or Create the Project

```bash
cd D:\NeuroLab\DocChat
```

### 2. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Edit the `.env` file in the root folder:

```env
SECRET_KEY=your_generated_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DATABASE_URL=postgresql://postgres:[YOUR-PASSWORD]@db.xxxxxxxxxxxx.supabase.co:5432/postgres
```

Generate a secure secret key:
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### 5. Setup Supabase

1. Go to [https://supabase.com](https://supabase.com) and create a free account
2. Create a new project named `docchat`
3. Go to **Settings → Database → Connection String → URI**
4. Copy the URI and paste it as `DATABASE_URL` in your `.env` file

### 6. Run the App

```bash
uvicorn backend.main:app --reload
```

Visit **http://127.0.0.1:8000/docs** to explore the API.

---

## 📖 How to Use

1. **Register** — `POST /auth/register` with username, email, password
2. **Login** — `POST /auth/login` to get your JWT token
3. **Authorize** — Click the 🔒 Authorize button in `/docs` and paste your token
4. **Upload PDF** — `POST /rag/upload` with your PDF file
5. **Ask Questions** — `POST /rag/query` with your question

---

## 🔒 How Multi-Tenancy Works

Each user gets a unique `tenant_id` (UUID) when they register. Every PDF uploaded by a user is stored in a **separate ChromaDB collection** namespaced by their `tenant_id`. This means:

- User A **cannot** access User B's documents
- Each user only gets answers from **their own uploaded PDFs**
- Data isolation is enforced at both the database and vector store level

---

## 🧩 Adding Features Later

The project is structured for easy extension:

| Feature | Where to Add |
|---|---|
| LLM answer generation (OpenAI/Ollama) | `rag_logics/rag.py` → `query_rag()` |
| Document listing / deletion | `routes/rag_routes.py` |
| User profile management | `routes/auth_routes.py` |
| New database tables | `backend/models.py` |
| New UI pages | `templates/` + route in `backend/main.py` |
| Chat history | New table + new route |

---

## 📦 Requirements

- Python 3.10+
- Git
- Supabase account (free tier works)
- Internet connection (for first-time model download ~90MB)

---

## 👨‍💻 Author

Built with ❤️ as part of the **NeuroLab** project series.
