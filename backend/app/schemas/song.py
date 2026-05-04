from pydantic import BaseModel


class SongBase(BaseModel):
    title: str
    artist: str | None = None
    lyrics: str
    category: str | None = "Other"


class SongCreate(SongBase):
    pass


class SongUpdate(BaseModel):
    title: str | None = None
    artist: str | None = None
    lyrics: str | None = None
    category: str | None = None


class SongRead(SongBase):
    id: int
    created_by: int | None = None

    model_config = {
        "from_attributes": True,
    }
