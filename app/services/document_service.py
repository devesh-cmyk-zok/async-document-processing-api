
from pathlib import Path
from uuid import uuid4

from sqlalchemy.orm import Session

from app.models.document import Document


UPLOAD_DIR = Path("uploads")


def create_document(db: Session, filename: str, file_content: bytes):
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    stored_filename = f"{uuid4().hex}.pdf"
    file_path = UPLOAD_DIR / stored_filename

    try:
        file_path.write_bytes(file_content)

        new_document = Document(
            filename=filename,
            file_path=file_path.as_posix(),
            status="uploaded"
        )

        db.add(new_document)
        db.commit()
        db.refresh(new_document)

        return new_document

    except Exception:
        db.rollback()

        if file_path.exists():
            file_path.unlink()

        raise


def update_document_text(
    db: Session,
    document_id: int,
    extracted_text: str
):
    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if not document:
        return None

    document.extracted_text = extracted_text
    document.status = "completed"

    db.commit()
    db.refresh(document)

    return document
