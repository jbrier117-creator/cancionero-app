from datetime import date
from typing import List

from pydantic import BaseModel

from app.schemas.song import SongRead


class SetlistBase(BaseModel):
    name: str
    event_date: date
    notes: str | None = None
    song_ids: List[int] = []


class SetlistCreate(SetlistBase):
    pass


class SetlistUpdate(BaseModel):
    name: str | None = None
    event_date: date | None = None
    notes: str | None = None
    song_ids: List[int] | None = None


class SetlistRead(SetlistBase):
    id: int
    songs: List[SongRead] = []

    model_config = {
        "from_attributes": True,
    }
