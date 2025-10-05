from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(title="Personal Notes API")

# allow streamlit to access FastAPI

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

notes = {}
note_id_counter = 1

@app.get("/notes")
def get_notes():
    return notes

@app.post("/notes")
def add_notes(note: str):
    global note_id_counter 
    notes [note_id_counter]= note
    note_id_counter += 1
    return {"id": note_id_counter -1, "note" : note }

@app.delete("/notes/{note_id}")
def delete_note (note_id: int):
    if note_id in notes:
        del notes [note_id]
        return{"message": "Note deketed"}
    return{"error": "Note not found"}
