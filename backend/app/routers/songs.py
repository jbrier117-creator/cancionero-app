from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user, require_admin
from app.models.song import Song
from app.schemas.song import SongCreate, SongRead, SongUpdate

router = APIRouter()


@router.get("/", response_model=list[SongRead])
def list_songs(
    search: str | None = Query(None, description="Search title or lyrics"),
    category: str | None = Query(None, description="Filter by category"),
    db: Session = Depends(get_db),
):
    query = db.query(Song)
    if search:
        query = query.filter(
            (Song.title.ilike(f"%{search}%")) | (Song.lyrics.ilike(f"%{search}%"))
        )
    if category:
        query = query.filter(Song.category == category)
    return query.order_by(Song.title).all()


@router.post("/", response_model=SongRead)
def create_song(song_in: SongCreate, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    song = Song(**song_in.model_dump(), created_by=current_user.id)
    db.add(song)
    db.commit()
    db.refresh(song)
    return song


@router.put("/{song_id}", response_model=SongRead)
def update_song(song_id: int, song_in: SongUpdate, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    song = db.query(Song).filter(Song.id == song_id).first()
    if not song:
        raise HTTPException(status_code=404, detail="Song not found")
    for field, value in song_in.model_dump(exclude_none=True).items():
        setattr(song, field, value)
    db.commit()
    db.refresh(song)
    return song


@router.delete("/{song_id}")
def delete_song(song_id: int, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    song = db.query(Song).filter(Song.id == song_id).first()
    if not song:
        raise HTTPException(status_code=404, detail="Song not found")
    db.delete(song)
    db.commit()
    return {"detail": "Song deleted"}
