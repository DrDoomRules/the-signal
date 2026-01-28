from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.mount("/static", StaticFiles(directory="../frontend/dist"), name="static")

@app.get("/")
def serve_app():
    return FileResponse("../frontend/dist/index.html")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "Backend is running"}
from pydantic import BaseModel
import random
from datetime import datetime
import random

class Question(BaseModel):
    text: str

from datetime import datetime
import random

@app.post("/oracle")
def oracle(question: Question):
    text = question.text.lower()
    hour = datetime.now().hour

    responses = [
        " Every choice leaves a shadow.",
        " Power always demands a sacrifice.",
        " Some doors close forever once opened.",
        " The system remembers what you try to forget."
    ]

    # Secret midnight mode
    if 0 <= hour <= 4:
        msg = " The veil is thin at this hour."

    # Secret fan mode
    elif "klaus" in text or "original" in text:
        msg = " The Originals never truly die."

    # Silence mode
    elif text.strip() == "":
        msg = " Even silence speaks."

    # Normal mode
    else:
        msg = random.choice(responses)

    return {"response": msg}

