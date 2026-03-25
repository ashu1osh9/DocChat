import os
from databases import Database
from sqlalchemy import create_engine, MetaData
from dotenv import load_dotenv

load_dotenv()

# Supabase PostgreSQL URL from .env
DATABASE_URL = os.getenv("DATABASE_URL")

# Async database instance for use with FastAPI
database = Database(DATABASE_URL)

# Metadata object to hold table definitions
metadata = MetaData()

# SQLAlchemy engine — used for creating tables synchronously at startup
engine = create_engine(DATABASE_URL)
