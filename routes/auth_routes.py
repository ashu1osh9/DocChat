from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel, EmailStr
from backend.database import database
from backend.models import users
from backend.auth import (
    hash_password,
    verify_password,
    create_access_token,
    generate_tenant_id,
    get_current_user,
)

router = APIRouter()


# --- Schemas ---

class RegisterRequest(BaseModel):
    username: str
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str


# --- Routes ---

@router.post("/register", status_code=201)
async def register(data: RegisterRequest):
    # Check if username already exists
    existing = await database.fetch_one(users.select().where(users.c.username == data.username))
    if existing:
        raise HTTPException(status_code=400, detail="Username already taken")

    # Check if email already exists
    existing_email = await database.fetch_one(users.select().where(users.c.email == data.email))
    if existing_email:
        raise HTTPException(status_code=400, detail="Email already registered")

    # Create user with a unique tenant_id
    query = users.insert().values(
        username=data.username,
        email=data.email,
        hashed_password=hash_password(data.password),
        tenant_id=generate_tenant_id(),
    )
    await database.execute(query)
    return {"message": f"User '{data.username}' registered successfully"}


@router.post("/login", response_model=TokenResponse)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    # Fetch user by username
    user = await database.fetch_one(users.select().where(users.c.username == form_data.username))

    if not user or not verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(status_code=401, detail="Invalid username or password")

    token = create_access_token({"sub": user["username"]})
    return {"access_token": token, "token_type": "bearer"}


@router.get("/me")
async def get_me(current_user=Depends(get_current_user)):
    return {
        "username": current_user["username"],
        "email": current_user["email"],
        "tenant_id": current_user["tenant_id"],
    }
