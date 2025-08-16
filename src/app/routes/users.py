from fastapi import APIRouter, Depends, HTTPException
from app.database import db
from app.auth import hash_password, verify_password, create_access_token, oauth2_scheme, decode_access_token
from pydantic import BaseModel, EmailStr

router = APIRouter(prefix="/api/users", tags=["Users"])

class RegisterUser(BaseModel):
    username: str
    email: EmailStr
    password: str

class LoginUser(BaseModel):
    email: EmailStr
    password: str

@router.post("/register")
async def register(user: RegisterUser):
    if await db.users.find_one({"email": user.email}):
        raise HTTPException(400, "User already exists")
    user_dict = user.dict()
    user_dict["password"] = hash_password(user.password)
    await db.users.insert_one(user_dict)
    return {"message": "User registered successfully"}

@router.post("/login")
async def login(user: LoginUser):
    db_user = await db.users.find_one({"email": user.email})
    if not db_user or not verify_password(user.password, db_user["password"]):
        raise HTTPException(401, "Invalid credentials")
    token = create_access_token({"sub": db_user["email"]})
    return {"access_token": token, "token_type": "bearer"}

async def get_current_user(token: str = Depends(oauth2_scheme)):
    payload = decode_access_token(token)
    email = payload.get("sub")
    user = await db.users.find_one({"email": email})
    return user
