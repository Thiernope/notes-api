from fastapi import APIRouter, HTTPException, status, Query
from typing import List, Optional
from datetime import datetime
from app.models import NoteCreate, NoteUpdate, NoteResponse
from app.database import notes_db, note_id_counter

router = APIRouter(prefix="/notes", tags=["notes"])

@router.post("/", response_model=NoteResponse, status_code=status.HTTP_201_CREATED)
def create_note(note: NoteCreate):
    global note_id_counter
    new_note = {
        "id": note_id_counter,
        "title": note.title,
        "content": note.content,
        "created_at": datetime.now()
    }
    notes_db.append(new_note)
    note_id_counter += 1
    return new_note

@router.get("/", response_model=List[NoteResponse])
def get_notes(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1),
    title: Optional[str] = None
):
    results = notes_db
    if title:
        results = [n for n in results if title.lower() in n["title"].lower()]
    
    return results[skip : skip + limit]

@router.get("/{note_id}", response_model=NoteResponse)
def get_note(note_id: int):
    for note in notes_db:
        if note["id"] == note_id:
            return note
    raise HTTPException(status_code=404, detail="Note not found")

@router.put("/{note_id}", response_model=NoteResponse)
def update_note(note_id: int, note_update: NoteUpdate):
    for note in notes_db:
        if note["id"] == note_id:
            if note_update.title is not None:
                note["title"] = note_update.title
            if note_update.content is not None:
                note["content"] = note_update.content
            return note
    raise HTTPException(status_code=404, detail="Note not found")

@router.delete("/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(note_id: int):
    global notes_db
    for i, note in enumerate(notes_db):
        if note["id"] == note_id:
            notes_db.pop(i)
            return
    raise HTTPException(status_code=404, detail="Note not found")
