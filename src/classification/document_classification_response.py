from pydantic import BaseModel
from src.core.document_label import DocumentLabel


class DocumentClassificationResponse(BaseModel):
    label: DocumentLabel