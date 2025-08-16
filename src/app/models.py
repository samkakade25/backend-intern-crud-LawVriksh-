from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime

class User(BaseModel):
    username: str
    email: EmailStr
    password: str

class BlogPost(BaseModel):
    title: str
    content: str
    author: str
    created_at: datetime = datetime.utcnow()
    updated_at: Optional[datetime] = None
    likes: List[str] = [] 
    comments: List[dict] = []  
