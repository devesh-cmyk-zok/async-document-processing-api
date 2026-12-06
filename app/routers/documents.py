
from pathlib import Path

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.document import DocumentResponse, DocumentTextResponse
from app.services.document_service import create_document
from app.tasks.document_processing_tasks import process_document_task
from app.models.document import Document

from uuid import uuid4

router = APIRouter(prefix="/documents", tags=["Documents"])

MAX_FILE_SIZE = 10 * 1024 * 1024


@router.post(
    "/upload",
    response_model=DocumentResponse,
    status_code=201
)


def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is required"
        )

    filename = Path(file.filename.replace("\\", "/")).name

    if not filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    file_content = file.file.read(MAX_FILE_SIZE + 1)

    if len(file_content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size exceeds 10 MB limit"
        )

    if not file_content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty"
        )

    if not file_content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file"
        )

    document = create_document(
        db=db,
        filename=filename,
        file_content=file_content
    )

    document_id = document.id

    # Generate the task ID before submitting the task
    task_id = str(uuid4())

    # Save status and task ID first
    document.status = "queued"
    document.task_id = task_id

    db.commit()
    db.refresh(document)

    try:
        process_document_task.apply_async(
            args=[document_id],
            task_id=task_id
        )

    except Exception:
        db.rollback()

        document = (
            db.query(Document)
            .filter(Document.id == document_id)
            .first()
        )

        if document:
            document.status = "failed"
            db.commit()

        raise HTTPException(
            status_code=503,
            detail="Document uploaded but background task could not be queued"
        )

    return document


@router.get(
    "/{document_id}",
    response_model=DocumentResponse
)
def get_document(
    document_id: int,
    db: Session = Depends(get_db)
):
    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    return document


@router.get(
    "/{document_id}/text",
    response_model=DocumentTextResponse
)
def get_document_text(
    document_id: int,
    db: Session = Depends(get_db)
):
    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    if document.status != "completed":
        raise HTTPException(
            status_code=409,
            detail="Document processing is not completed"
        )

    return document
