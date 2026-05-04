from datetime import datetime
from pydantic import BaseModel, EmailStr


class UserBase(BaseModel):
    email: EmailStr
    full_name: str | None = None


class UserCreate(UserBase):
    password: str
    role: str | None = "user"


class UserRead(UserBase):
    id: int
    role: str
    created_at: datetime

    model_config = {
        "from_attributes": True,
    }
