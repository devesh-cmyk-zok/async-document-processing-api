
from app.models.document import Document
from app.routers import documents as documents_router


def test_upload_document(client, monkeypatch, tmp_path):

    # Store test uploads in a temporary directory
    from app.services import document_service

    monkeypatch.setattr(
        document_service,
        "UPLOAD_DIR",
        tmp_path
    )

    # Mock Celery so tests don't need Redis or a worker
    def fake_apply_async(*args, **kwargs):
        return None

    monkeypatch.setattr(
        documents_router.process_document_task,
        "apply_async",
        fake_apply_async
    )

    response = client.post(
        "/api/v1/documents/upload",
        files={
            "file": (
                "sample.pdf",
                b"%PDF-1.4 test document",
                "application/pdf"
            )
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["filename"] == "sample.pdf"
    assert data["status"] == "queued"
    assert data["task_id"] is not None


def test_reject_non_pdf(client):

    response = client.post(
        "/api/v1/documents/upload",
        files={
            "file": (
                "sample.txt",
                b"Hello world",
                "text/plain"
            )
        }
    )

    assert response.status_code == 400


def test_reject_invalid_pdf(client):

    response = client.post(
        "/api/v1/documents/upload",
        files={
            "file": (
                "sample.pdf",
                b"This is not a PDF",
                "application/pdf"
            )
        }
    )

    assert response.status_code == 400


def test_document_not_found(client):

    response = client.get(
        "/api/v1/documents/99999"
    )

    assert response.status_code == 404


def test_text_not_available_before_completion(client, test_db):

    document = Document(
        filename="sample.pdf",
        file_path="uploads/sample.pdf",
        status="queued"
    )

    test_db.add(document)
    test_db.commit()
    test_db.refresh(document)

    response = client.get(
        f"/api/v1/documents/{document.id}/text"
    )

    assert response.status_code == 409
