from typing import List, Dict
from app.models import NoteResponse

# In-memory database
notes_db: List[Dict] = []
note_id_counter = 1
