# Async Document Processing API

An asynchronous PDF document processing system built using **FastAPI, Celery, Redis and PostgreSQL**.

The application allows users to upload PDF documents, process them in the background, and retrieve extracted text through REST API endpoints.

## Features

- PDF document upload through REST APIs
- File validation and size restrictions
- Asynchronous background processing using Celery
- Redis as the Celery message broker and result backend
- PDF text extraction using pypdf
- PostgreSQL database integration using SQLAlchemy
- Document processing status tracking
- Background task retry handling for database operational errors
- Structured application logging
- Automated API testing using pytest

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API framework |
| PostgreSQL | Persistent document storage |
| SQLAlchemy | ORM and database operations |
| Redis | Message broker and task result backend |
| Celery | Asynchronous task processing |
| pypdf | PDF text extraction |
| Pytest | Automated testing |

## Architecture

The application follows an asynchronous processing architecture.

1. The client uploads a PDF through FastAPI.
2. FastAPI validates and saves the document.
3. PostgreSQL stores the document metadata and task ID.
4. FastAPI submits a background task to Celery.
5. Redis acts as the message broker.
6. A Celery worker retrieves and processes the task.
7. The PDF extraction service extracts text using pypdf.
8. PostgreSQL stores the extracted text and updates the processing status.
9. The client retrieves document details and extracted text through API endpoints.

## Project Structure

```text
app/
├── core/
├── database/
├── models/
├── routers/
├── schemas/
├── services/
├── tasks/
├── celery_app.py
└── main.py

tests/
uploads/
.env.example
.gitignore
requirements.txt
README.md
```

## Prerequisites

- Python 3.10 or newer
- PostgreSQL
- Redis
- Docker Desktop (if running Redis through Docker)

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/devesh-cmyk-zok/async-document-processing-api.git
cd async-document-processing-api
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using `.env.example` as a reference.

Configure your PostgreSQL connection and Redis URLs.

### 5. Create the PostgreSQL database

Create a database named:

```text
document_processor
```

Ensure your configured PostgreSQL user has access to it.

The application currently creates its SQLAlchemy tables during startup. The `task_id` column must also be present in the database schema.

### 6. Start Redis

If using the existing Docker container:

```powershell
docker start redis-learning
```

Verify the connection:

```powershell
docker exec -it redis-learning redis-cli ping
```

Expected response:

```text
PONG
```

### 7. Start the Celery worker

Open a separate terminal:

```powershell
celery -A app.celery_app:celery_app worker --loglevel=info --pool=solo
```

### 8. Start FastAPI

Open another terminal:

```powershell
uvicorn app.main:app --reload
```

Application:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

Base URL:

```text
/api/v1
```

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health/` | Application health check |
| GET | `/health/redis` | Redis health check |
| POST | `/documents/upload` | Upload a PDF |
| GET | `/documents/{document_id}` | Retrieve document details and status |
| GET | `/documents/{document_id}/text` | Retrieve extracted text |
| POST | `/tasks/test` | Trigger a Celery demonstration task |
| GET | `/tasks/{task_id}` | Retrieve a Celery task result |
| POST | `/tasks/test-failure` | Trigger a demonstration failure task |

The task demonstration endpoints may be removed during final cleanup if they are not retained in the application.

## Document Processing Statuses

| Status | Meaning |
|---|---|
| uploaded | Document has been stored |
| queued | Background task has been submitted |
| processing | Worker is processing the document |
| completed | Text extraction succeeded |
| failed | Processing failed |

## Testing

Run the automated test suite:

```bash
python -m pytest -v
```

The tests cover:

- Successful PDF upload
- Rejection of non-PDF files
- Invalid PDF validation
- Missing document handling
- Extracted text availability checks

The API tests use an isolated SQLite test database rather than the application's PostgreSQL database.

## Limitations

- Text extraction is designed for text-based PDFs.
- Scanned/image-only PDFs do not currently undergo OCR.
- The application is intended as a local development project and does not include a production deployment configuration.
- Authentication and multi-user access control are not currently implemented.

## Author

**Devesh Ingale**

GitHub: https://github.com/devesh-cmyk-zok

LinkedIn: https://linkedin.com/in/devesh-ingale-2a803027