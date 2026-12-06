
import logging

from sqlalchemy.exc import OperationalError

from app.celery_app import celery_app
from app.database.session import SessionLocal
from app.services.document_processing_service import process_document


logger = logging.getLogger(__name__)


@celery_app.task(
    bind=True,
    autoretry_for=(OperationalError,),
    retry_backoff=True,
    retry_backoff_max=60,
    retry_kwargs={"max_retries": 3}
)
def process_document_task(self, document_id: int):

    db = SessionLocal()

    try:
        logger.info("Starting document processing: %s", document_id)

        document = process_document(
            db=db,
            document_id=document_id
        )

        logger.info("Document processed successfully: %s", document_id)

        return {
            "document_id": document_id,
            "status": document.status,
            "message": "Document processed successfully"
        }

    except Exception:
        logger.exception("Document processing failed: %s", document_id)
        raise

    finally:
        db.close()
