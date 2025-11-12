from pydantic import BaseModel


class DocumentClassificationRequest(BaseModel):
    document_name: str
    document_text: str
    document_extension: str | None
    project_type: str | None