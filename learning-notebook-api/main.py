from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
app = FastAPI()

class Note(BaseModel):
    term: str
    defination: str
    js_equivalent: str | None = None
    tags: list[str] = []
    learned: bool = False

class NoteUpdate(BaseModel):
    term: str | None = None
    defination: str | None = None
    js_equivalent: str | None = None
    tags: list[str] | None = None
    learned: bool | None = None

@app.get("/")
def root():
    return {"message": "learning notebook api is running"}

notes = [
    {
        "id": 1,
        "term": "variable",
        "definition": "A name that stores a value.",
        "js_equivalent": "let / const",
        "tags": ["python", "basics"],
        "learned": True,
    },
    {
        "id": 2,
        "term": "list",
        "definition": "An ordered collection of values.",
        "js_equivalent": "Array",
        "tags": ["python", "data"],
        "learned": True,
    },
    {
        "id": 3,
        "term": "dict",
        "definition": "Key-value pairs, like a JavaScript object.",
        "js_equivalent": "Object",
        "tags": ["python", "data"],
        "learned": False,
    },
    {
        "id": 4,
        "term": "function",
        "definition": "A reusable block of code defined with def.",
        "js_equivalent": "function",
        "tags": ["python", "basics"],
        "learned": False,
    },
]

# get all terms
@app.get("/terms")
def get_terms(tag: str | None = None, q: str | None = None):
    result = []

    for note in notes:
        if tag and tag not in note["tags"]:
            continue
        if q and q.lower() not in note["term"].lower():
            continue
        result.append(note)

    return result

# get single terms
@app.get("/terms/{term_id}")
def get_term(term_id: int):
    for note in notes:
        if note["id"] == term_id:
            return note
    raise HTTPException(status_code=404, detail="Term not Found")

# create term
@app.post("/terms", status_code=201)
def add_term(note: Note):
    new_note = 1
    for existing in notes:
        if existing["id"] >= new_note:
            new_note = existing["id"] + 1
    new_note.update(note)
    notes.append(new_note)
    return new_note

# update term
@app.patch("/terms/{term_id}")
def update_term(term_id: int, data: NoteUpdate):
    print("Data", data)
    for note in notes:
        if note["id"] == term_id:
            note.update(data.model_dump(exclude_unset=True))
            return note

    return {"message": "Term not found"}    

# delete term
@app.delete("/term/{term_id}")
def delete_term(term_id: int):
    for note in notes:
        if note["id"] == term_id:
            notes.remove(note)
            return note
    raise HTTPException(status_code=404, detail="Term not found")
