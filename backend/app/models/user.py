from datetime import datetime
from enum import Enum

from sqlalchemy import Column, Integer, String, DateTime

from app.core.database import Base


class UserRole(str, Enum):
    admin = "admin"
    user = "user"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    full_name = Column(String(255), nullable=True)
    hashed_password = Column(String(255), nullable=False)
    role = Column(String(50), default=UserRole.user.value, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
