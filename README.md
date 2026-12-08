# Palm Mind RAG and Interview Booking API

A FastAPI demo that combines document question answering with a conversational interview-booking flow. It uses OpenAI for embeddings and responses, Qdrant for vector search, Redis for short-lived chat state, and SQLite for document metadata and bookings.

## Features

- Ingest PDF and UTF-8 text files up to 10 MB.
- Split text into fixed-size overlapping chunks or sentence-preserving chunks.
- Retrieve relevant chunks and answer questions with source citations.
- Collect and validate interview booking details over multiple messages.
- Persist bookings locally and reject duplicate date-and-time slots.
- Keep chat history for 24 hours, with at most 12 messages per session.
- Run the API and its supporting services with Docker Compose.

## Requirements

- Docker Desktop with Docker Compose, or Python 3.11 for local tests.
- An OpenAI API key. OpenAI usage may incur charges.

The pinned dependencies are tested with Python 3.11. The Docker image uses Python 3.11.

## Run with Docker Compose

From the project directory:

```powershell
Copy-Item .env.example .env
```

Edit `.env` and set `OPENAI_API_KEY` to your own key. Do not commit `.env`.

```powershell
docker compose up --build
```

The API listens on `http://localhost:8000` and is bound to the local machine. The OpenAPI schema is available at `http://localhost:8000/openapi.json`; the interactive Swagger and ReDoc pages are disabled.

Stop the services with `docker compose down`. The named volumes preserve the SQLite database, Qdrant vectors, and Redis data. To delete that stored demo data as well, run `docker compose down -v`.

## Run tests locally

Use Python 3.11:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest -q
```

The unit tests do not require Docker services or an OpenAI API key. Starting the full API requires Qdrant, Redis, and `OPENAI_API_KEY`; Docker Compose starts Qdrant and Redis for you.

## Try the API

Create a UTF-8 file named `sample.txt` containing:

```text
Palm Mind interviews are conducted online. Candidates should prepare Python and REST APIs.
```

In PowerShell, use `curl.exe` (rather than the `curl` alias):

```powershell
curl.exe -F "file=@sample.txt" -F "strategy=fixed" http://localhost:8000/documents/ingest
curl.exe -H "Content-Type: application/json" -d '{"session_id":"demo-12345","message":"How are interviews conducted?"}' http://localhost:8000/chat
```

Use `strategy=sentence` to select sentence-preserving chunking. Chat requests use a session ID containing 8–80 letters, digits, underscores, or hyphens. To try booking, send a request to `/chat` asking to book an interview, then provide the requested name, email, date, and time in follow-up messages.

## Project layout

```text
app/
  chunking.py    Text chunking strategies
  db.py          SQLite connection and schema setup
  main.py        FastAPI endpoints and application flow
  schemas.py     Request and booking validation
  services.py    OpenAI, Qdrant, and Redis clients
tests/
  test_chunking.py
```

## Configuration

Copy `.env.example` to `.env` and configure:

| Variable | Purpose |
| --- | --- |
| `OPENAI_API_KEY` | Required key for OpenAI embeddings and chat |
| `CHAT_MODEL` | Chat model; defaults to `gpt-4o-mini` |
| `BOOKING_TZ` | Time zone used to interpret and validate interview times |

Docker Compose supplies the Qdrant and Redis URLs and stores the SQLite database in a persistent volume.

## Scope and safety

This is an educational, single-tenant demo, not a production-ready public service. It has no user authentication or authorization, and it stores booking details and uploaded document data. LLM requests send relevant document text and conversation data to the configured OpenAI service. Do not upload confidential or personal documents, commit API keys, or expose the service publicly without adding appropriate access controls, privacy safeguards, and operational protections.

Scanned PDFs need OCR, which is not included. Booking cancellation only clears an in-progress booking draft; it does not cancel an existing booking. Document ingestion spans Qdrant and SQLite, so rollback after a partial failure is best effort.
