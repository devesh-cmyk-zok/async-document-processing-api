
from pathlib import Path
from uuid import uuid4

from sqlalchemy.orm import Session

from app.models.document import Document


UPLOAD_DIR = Path("uploads")


def create_document(
    db: Session,
    filename: str,
    file_content: bytes
):
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    stored_filename = f"{uuid4().hex}.pdf"

    file_path = UPLOAD_DIR / stored_filename

    try:
        # Save the actual PDF file
        file_path.write_bytes(file_content)

        # Create the database record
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

        # Remove the saved file if database operation fails
        if file_path.exists():
            file_path.unlink()

        raise
