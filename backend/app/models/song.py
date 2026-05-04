from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship

from app.core.database import Base


class Song(Base):
    __tablename__ = "songs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    artist = Column(String(255), nullable=True)
    lyrics = Column(Text, nullable=False)
    category = Column(String(100), nullable=False, default="Other")
    created_by = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_by_user = relationship("User")
