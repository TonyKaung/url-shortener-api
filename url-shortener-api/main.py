from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
import random
import string
import re
from sqlalchemy.orm import Session
from database import engine
from models import URL

app = FastAPI()


class URLRequest(BaseModel):
    url: str


def is_valid_url(url):
    """Return True if url looks like a valid http/https URL, else False."""
    pattern = r"^https?://[^\s]+$"
    return bool(re.match(pattern, url))


def generate_short_code(length=6):
    """Generate a random alphanumeric code of given length."""
    characters = string.ascii_letters + string.digits
    return ''.join(random.choices(characters, k=length))


@app.get("/")
def home():
    return {"message": "URL Shortener API is running"}


@app.post("/shorten")
def shorten_url(request: URLRequest):
    if not is_valid_url(request.url):
        raise HTTPException(status_code=400, detail="Invalid URL")

    short_code = generate_short_code()

    with Session(engine) as session:
        while session.query(URL).filter(URL.short_code == short_code).first():
            short_code = generate_short_code()

        new_url = URL(short_code=short_code, original_url=request.url)
        session.add(new_url)
        session.commit()

    return {"short_code": short_code}


@app.get("/{short_code}")
def expand_url(short_code: str):
    with Session(engine) as session:
        result = session.query(URL).filter(URL.short_code == short_code).first()

        if result is None:
            raise HTTPException(status_code=404, detail="Short code not found")

        return RedirectResponse(url=result.original_url)