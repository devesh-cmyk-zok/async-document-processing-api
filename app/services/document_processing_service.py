
from sqlalchemy.orm import Session

from app.models.document import Document
from app.services.pdf_service import extract_text_from_pdf
from app.services.document_service import update_document_text


def process_document(db: Session, document_id: int):
    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if not document:
        raise ValueError(f"Document {document_id} not found")

    try:
        document.status = "processing"
        db.commit()

        extracted_text = extract_text_from_pdf(document.file_path)

        updated_document = update_document_text(
            db=db,
            document_id=document_id,
            extracted_text=extracted_text
        )

        return updated_document

    except Exception:
        db.rollback()

        document = db.query(Document).filter(
            Document.id == document_id
        ).first()

        if document:
            document.status = "failed"
            db.commit()

        raise
