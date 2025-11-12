from pydantic import BaseModel
from src.core.document_label import DocumentLabel

class RiskIdentificationRequest(BaseModel):
    document_text: str
    document_name: str
    document_label: DocumentLabel
    project_type: str | None