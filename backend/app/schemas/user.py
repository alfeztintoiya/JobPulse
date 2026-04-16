from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional, Dict, Any
from datetime import datetime
import uuid

class UserBase(BaseModel):
    email: EmailStr
    preferences: Optional[Dict[str, Any]] = None
    is_active: bool = True

class UserCreate(UserBase):
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(UserBase):
    id: uuid.UUID
    is_verified: bool
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)

class TokenData(BaseModel):
    sub: str

class MessageResponse(BaseModel):
    message: str
