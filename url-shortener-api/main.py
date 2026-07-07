import re
from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
import random
import string


app = FastAPI()

# in-memory storage for now
urls = {}


class URLRequest(BaseModel):
    url: str

    
def is_valid_url(url):
    """Return True if url looks like a valid http/https URL, else False."""
    # use a regex to check the format
    pattern = r"^https?://[^\s]+$"
    return bool(re.match(pattern, url))


def generate_short_code(length=6):
    """Generate a random alphanumeric code of given length."""
    # use random.choices() with string.ascii_letters + string.digits
    characters = string.ascii_letters + string.digits
    return ''.join(random.choices(characters, k=length))


@app.get("/")
def home():
    return {"message": "URL Shortener API is running"}


@app.post("/shorten")
def shorten_url(request: URLRequest):
    # validate the URL
    if not is_valid_url(request.url):
        raise HTTPException(status_code=400, detail="Invalid URL")
    
    short_code = generate_short_code() # generate a short code
    while short_code in urls: # make sure no duplicate codes
        short_code = generate_short_code()
    urls[short_code] = request.url # store it in urls

    return {"short_code": short_code} # return the short code


@app.get("/{short_code}")
def expand_url(short_code: str):
    # look up short_code in urls
    original_url = urls.get(short_code)
    # if found, redirect to the original URL, else return a 404 error
    if original_url:
        return RedirectResponse(original_url)
    else:
        raise HTTPException(status_code=404, detail="Short code not found")
    