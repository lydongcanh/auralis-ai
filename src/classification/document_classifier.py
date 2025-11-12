from llama_index.llms.groq import Groq
from llama_index.core.llms import ChatMessage

from src.classification.document_classification_request import DocumentClassificationRequest
from src.classification.document_classification_response import DocumentClassificationResponse
from src.core.document_label import DocumentLabel
from src.utils.env import get_required_env


class DocumentClassifier:
    def __init__(self):
        model = get_required_env("LLM_MODEL")
        api_key = get_required_env("GROQ_API_KEY")

        self.llm = Groq(model=model, api_key=api_key)

    def _build_system_prompt(self) -> str:
        label_options = "\n".join([
            f"- {label.value}: {label.description}" 
            for label in DocumentLabel
        ])
        
        return f"""
        You are an expert document classification system. Analyze documents and classify them into ONE of the following categories:
            {label_options}
            INSTRUCTIONS:
            1. Read the document content carefully
            2. Consider document metadata (filename, extension, project context) if provided
            3. Select the MOST appropriate category
            4. Respond with ONLY the category identifier (e.g., "financial_statement", "nda_contract")
            5. Do not include explanations, punctuation, or additional text

        Be precise and consistent in your classification.
        """

    def _build_user_prompt(self, request: DocumentClassificationRequest) -> str:
        context_parts = [f"Document Name: {request.document_name}"]
        if request.document_extension:
            context_parts.append(f"File Type: {request.document_extension}")
        if request.project_type:
            context_parts.append(f"Project Context: {request.project_type}")
        
        context = "\n".join(context_parts)
        
        return f"""{context}
        Document Content:
        {request.document_text.strip()}

        Classification:"""

    def _match_label(self, label_text: str) -> DocumentLabel:
        normalized_text = label_text.lower().replace("_", " ")
        
        for label in DocumentLabel:
            label_value = label.value.lower().replace("_", " ")
            label_name = label.name.lower().replace("_", " ")
            
            # Check for exact or partial match
            if (normalized_text == label_value or 
                normalized_text == label_name or
                label_value in normalized_text or 
                normalized_text in label_value or
                label_name in normalized_text or 
                normalized_text in label_name):
                return label
        
        # Default to MISCELLANEOUS if no match found
        return DocumentLabel.MISCELLANEOUS

    async def classify_async(self, request: DocumentClassificationRequest) -> DocumentClassificationResponse:
        system_prompt = ChatMessage(role="system", content=self._build_system_prompt())
        user_prompt = ChatMessage(role="user", content=self._build_user_prompt(request))

        response = await self.llm.achat([system_prompt, user_prompt])
        label_text = (response.message.content or "").strip()
        
        matched_label = self._match_label(label_text)
        
        return DocumentClassificationResponse(label=matched_label)

