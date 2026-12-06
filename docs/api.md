# API Reference

Base URL:

`http://127.0.0.1:8000/api/v1`

## 1. Health Check

**GET** `/health/`

Checks whether the application is running.

## 2. Redis Health Check

**GET** `/health/redis`

Checks Redis connectivity.

## 3. Upload Document

**POST** `/documents/upload`

Uploads a PDF and queues background processing.

Request: multipart/form-data

Field: `file`

Example response:

```json
{
  "id": 1,
  "filename": "sample.pdf",
  "status": "queued",
  "task_id": "celery-task-id",
  "created_at": "2026-12-06T10:00:00"
}
```

## 4. Get Document

**GET** `/documents/{document_id}`

Returns document metadata and its current processing status.

Possible responses:

- 200: Document found
- 404: Document not found

## 5. Get Extracted Text

**GET** `/documents/{document_id}/text`

Returns the extracted text once processing has completed.

Possible responses:

- 200: Extracted text returned
- 404: Document not found
- 409: Processing has not completed

## 6. Task Demonstration Endpoints

If retained in the application:

- **POST** `/tasks/test`
- **GET** `/tasks/{task_id}`
- **POST** `/tasks/test-failure`

These endpoints demonstrate Celery task submission and result retrieval.

For interactive request examples and response schemas, visit `/docs`.
