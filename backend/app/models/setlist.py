from datetime import datetime
from sqlalchemy import Column, Integer, String, Date, Table, ForeignKey
from sqlalchemy.orm import relationship

from app.core.database import Base

setlist_song_association = Table(
    "setlist_song",
    Base.metadata,
    Column("setlist_id", Integer, ForeignKey("setlists.id"), primary_key=True),
    Column("song_id", Integer, ForeignKey("songs.id"), primary_key=True),
)


class Setlist(Base):
    __tablename__ = "setlists"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    event_date = Column(Date, nullable=False)
    notes = Column(String(512), nullable=True)
    created_at = Column(Date, default=datetime.utcnow)
    songs = relationship("Song", secondary=setlist_song_association, backref="setlists")
