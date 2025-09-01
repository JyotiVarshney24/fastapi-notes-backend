from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from supabase import create_client, Client

# --------------------
# Supabase setup
# --------------------
SUPABASE_URL = "https://ckagpwfxybeeesuctyxi.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhZmFzZSIsInJlZiI6ImNrYWdwd2Z4eWJlZWVzdWN0eXhpIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTY3NTU4NDEsImV4cCI6MjA3MjMzMTg0MX0.JW5HAfS_qiOE42apPl00u0JyUmO5qMrCwgRNJiV8QcE"
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# --------------------
# FastAPI app
# --------------------
app = FastAPI()

# --------------------
# CORS setup
# --------------------
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --------------------
# Pydantic models
# --------------------
class Note(BaseModel):
    title: str
    content: str

# --------------------
# Routes
# --------------------
@app.get("/")
def home():
    return {"message": "FastAPI Notes App Running!"}

@app.post("/notes")
def add_note(note: Note):
    data = {"title": note.title, "content": note.content}
    response = supabase.table("notes").insert(data).execute()
    if response.error:
        raise HTTPException(status_code=400, detail=response.error.message)
    return {"message": "Note added successfully", "data": response.data}

@app.get("/notes")
def get_notes():
    response = supabase.table("notes").select("*").execute()
    if response.error:
        raise HTTPException(status_code=400, detail=response.error.message)
    return {"notes": response.data}

@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    response = supabase.table("notes").delete().eq("id", note_id).execute()
    if response.error:
        raise HTTPException(status_code=400, detail=response.error.message)
    if not response.data:
        raise HTTPException(status_code=404, detail="Note not found")
    return {"message": "Note deleted successfully"}
