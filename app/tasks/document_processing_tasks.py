
from app.celery_app import celery_app
from app.database.session import SessionLocal
from app.services.document_processing_service import process_document


@celery_app.task(bind=True)
def process_document_task(self, document_id: int):
    db = SessionLocal()

    try:
        print(f"Processing document ID: {document_id}")

        document = process_document(
            db=db,
            document_id=document_id
        )

        print(f"Document {document_id} processed successfully")

        return {
            "document_id": document_id,
            "status": document.status,
            "message": "Document processed successfully"
        }

    finally:
        db.close()
