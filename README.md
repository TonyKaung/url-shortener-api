# URL Shortener API

A REST API that shortens long URLs into short, shareable codes — built with FastAPI and backed by a PostgreSQL database.

🔗 **Live demo:** https://url-shortener-api-4u7u.onrender.com/docs

## Features

- Shorten any valid URL into a unique 6-character code
- Redirect from a short code back to the original URL
- URL validation using regular expressions
- Persistent storage with PostgreSQL (data survives server restarts)
- Auto-generated interactive API documentation (Swagger UI)
- Full test suite using pytest

## Tech Stack

- **FastAPI** — web framework for building the API
- **PostgreSQL** — relational database for persistent storage
- **SQLAlchemy** — ORM for interacting with the database
- **Pydantic** — request validation
- **pytest** — automated testing
- **Render** — deployment and hosting

## How it works

1. A user sends a `POST /shorten` request with a URL in the request body
2. The API validates the URL format using a regular expression
3. A random 6-character alphanumeric code is generated, checked against the database to avoid collisions, and saved
4. Visiting `GET /{short_code}` looks up the code in the database and redirects to the original URL, or returns a 404 if it doesn't exist

## API Endpoints

| Method | Endpoint         | Description                          |
|--------|------------------|---------------------------------------|
| GET    | `/`              | Health check                          |
| POST   | `/shorten`       | Shorten a URL                         |
| GET    | `/{short_code}`  | Redirect to the original URL          |

## Running locally

1. Clone the repo:
```bash
   git clone https://github.com/TonyKaung/url-shortener-api.git
   cd url-shortener-api
```

2. Install dependencies:
```bash
   pip install -r requirements.txt
```

3. Create a `.env` file with your PostgreSQL connection string:
...

4.Run the server:
```bash
   uvicorn main:app --reload
```

5. Visit `http://127.0.0.1:8000/docs` to try it out.

## Running tests

```bash
pytest test_main.py
```

## Possible future improvements

- Add click analytics per short URL
- Add user accounts so people can manage their own shortened links
- Add rate limiting to prevent abuse
- Add a simple frontend instead of relying only on the API docs
