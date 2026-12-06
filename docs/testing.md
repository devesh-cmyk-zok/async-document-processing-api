# Testing Guide

## Run automated tests

```powershell
python -m pytest -v
```

The test suite uses pytest, FastAPI TestClient and an isolated SQLite database.

## Test coverage

| Test | Expected result |
|---|---|
| Valid PDF upload | HTTP 201 |
| Non-PDF upload | HTTP 400 |
| Invalid PDF signature | HTTP 400 |
| Missing document | HTTP 404 |
| Text before completion | HTTP 409 |

## Manual integration testing

Start Redis, the Celery worker and FastAPI.

Upload a text-based PDF through Swagger.

Verify:

1. The API returns a document ID and task ID.
2. The Celery worker receives the task.
3. The document status changes to completed.
4. Extracted text is stored in PostgreSQL.
5. The extracted text endpoint returns the expected result.

Also test an image-only PDF and verify that processing fails when no extractable text is found.

## Important distinction

The automated API tests mock Celery task submission. They do not independently verify a live Redis/Celery integration.

The complete asynchronous workflow must also be verified manually with the actual services running.
