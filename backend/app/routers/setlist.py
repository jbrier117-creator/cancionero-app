from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.setlist import Setlist
from app.models.song import Song
from app.schemas.setlist import SetlistCreate, SetlistRead, SetlistUpdate

router = APIRouter()


@router.get("/", response_model=list[SetlistRead])
def list_setlists(db: Session = Depends(get_db)):
    return db.query(Setlist).order_by(Setlist.event_date.desc()).all()


@router.get("/today", response_model=list[SetlistRead])
def todays_setlists(db: Session = Depends(get_db)):
    from datetime import date

    return db.query(Setlist).filter(Setlist.event_date == date.today()).all()


@router.get("/{setlist_id}", response_model=SetlistRead)
def get_setlist(setlist_id: int, db: Session = Depends(get_db)):
    setlist = db.query(Setlist).filter(Setlist.id == setlist_id).first()
    if not setlist:
        raise HTTPException(status_code=404, detail="Setlist not found")
    return setlist


@router.post("/", response_model=SetlistRead)
def create_setlist(setlist_in: SetlistCreate, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    songs = db.query(Song).filter(Song.id.in_(setlist_in.song_ids)).all() if setlist_in.song_ids else []
    setlist = Setlist(name=setlist_in.name, event_date=setlist_in.event_date, notes=setlist_in.notes, songs=songs)
    db.add(setlist)
    db.commit()
    db.refresh(setlist)
    return setlist


@router.put("/{setlist_id}", response_model=SetlistRead)
def update_setlist(setlist_id: int, setlist_in: SetlistUpdate, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    setlist = db.query(Setlist).filter(Setlist.id == setlist_id).first()
    if not setlist:
        raise HTTPException(status_code=404, detail="Setlist not found")
    if setlist_in.name is not None:
        setlist.name = setlist_in.name
    if setlist_in.event_date is not None:
        setlist.event_date = setlist_in.event_date
    if setlist_in.notes is not None:
        setlist.notes = setlist_in.notes
    if setlist_in.song_ids is not None:
        setlist.songs = db.query(Song).filter(Song.id.in_(setlist_in.song_ids)).all()
    db.commit()
    db.refresh(setlist)
    return setlist


@router.delete("/{setlist_id}")
def delete_setlist(setlist_id: int, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    setlist = db.query(Setlist).filter(Setlist.id == setlist_id).first()
    if not setlist:
        raise HTTPException(status_code=404, detail="Setlist not found")
    db.delete(setlist)
    db.commit()
    return {"detail": "Setlist deleted"}
