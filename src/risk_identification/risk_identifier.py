import json
import textwrap
from llama_index.llms.groq import Groq
from llama_index.core.llms import ChatMessage

from src.risk_identification.risk_identification_request import RiskIdentificationRequest
from src.risk_identification.risk_identification_response import RiskIdentificationResponse
from src.risk_identification.risk_assessment_guidelines import RiskAssessmentGuidelines
from src.core.risk import Risk, RiskSeverity, RiskCategory
from src.utils.env import get_required_env


class RiskIdentifier:    
    def __init__(self):
        model = get_required_env("LLM_MODEL")
        api_key = get_required_env("GROQ_API_KEY")

        self.llm = Groq(model=model, api_key=api_key)
    
    def _build_system_prompt(self, document_label) -> str:
        severity_list = [s.value for s in RiskSeverity]
        category_list = [c.value for c in RiskCategory]
        
        severity_definitions = "\n".join([
            "  - critical: Immediate threat to business viability, legal compliance, or significant financial impact (>$1M or >10% revenue)",
            "  - high: Major concerns requiring urgent attention, potential material impact on operations or financials",
            "  - medium: Significant issues that should be addressed, moderate business impact",
            "  - low: Minor concerns or areas for improvement, limited immediate impact",
            "  - info: Informational findings, observations, or potential future considerations"
        ])
        
        category_formatted = "\n".join([f"  - {cat}" for cat in category_list])
        
        guidelines = RiskAssessmentGuidelines.get_guidelines(document_label)
        
        return textwrap.dedent(f"""
            You are an expert risk assessment analyst specializing in document due diligence.
            Your role is to identify, analyze, and categorize risks in business documents.

            DOCUMENT TYPE: {document_label.value}

            RISK ASSESSMENT GUIDELINES FOR THIS DOCUMENT TYPE:
            {guidelines}

            SEVERITY LEVELS (you MUST use exactly one of these):
            {severity_definitions}

            VALID VALUES: {', '.join(severity_list)}

            RISK CATEGORIES (you MUST use exactly one of these):
            {category_formatted}

            INSTRUCTIONS:
            1. Analyze the document carefully for material risks relevant to the document type

            2. For each risk you identify, you MUST provide:
               - category: ONLY from the predefined list above
               - severity: ONLY from the predefined list above
               - title: Clear, specific title (max 100 characters)
               - description: Detailed explanation of the risk and its implications
               - location: Reference to where in the document (section, page, clause) - if available
               - recommendation: Actionable mitigation strategy

            3. DO NOT create new category or severity values
               - Use ONLY the predefined values listed above
               - If a risk doesn't fit perfectly, use "other" category

            4. Focus on quality over quantity
               - Only report genuine, material risks
               - Be specific and evidence-based

            OUTPUT FORMAT (STRICT JSON):
            {{
                "risks": [
                    {{
                        "category": "one_of_the_valid_categories_above",
                        "severity": "one_of_the_valid_severities_above",
                        "title": "Brief risk title",
                        "description": "Detailed description of the risk and its implications",
                        "location": "Where in document (optional)",
                        "recommendation": "Suggested action or mitigation"
                    }}
                ]
            }}

            CRITICAL: Use ONLY the predefined category and severity values. Do not invent new ones.
        """).strip()

    def _build_user_prompt(self, request: RiskIdentificationRequest) -> str:        
        context_parts = [
            f"Document Name: {request.document_name}",
            f"Document Type: {request.document_label.value}"
        ]
        
        if request.project_type:
            context_parts.append(f"Project Context: {request.project_type}")
        
        context = "\n".join(context_parts)
        
        return textwrap.dedent(f"""
            {context}

            DOCUMENT CONTENT:
            {request.document_text.strip()}

            Please analyze this document and identify all material risks following the guidelines provided.
        """).strip()

    def _parse_llm_response(self, response_text: str) -> RiskIdentificationResponse:
        try:
            # Try to extract JSON if wrapped in markdown code blocks
            if "```json" in response_text:
                response_text = response_text.split("```json")[1].split("```")[0].strip()
            elif "```" in response_text:
                response_text = response_text.split("```")[1].split("```")[0].strip()
            
            data = json.loads(response_text)
            
            # Parse risks
            risks = []
            for risk_data in data.get("risks", []):
                # Safely parse category with fallback to OTHER
                try:
                    category = RiskCategory(risk_data["category"].lower())
                except ValueError:
                    category = RiskCategory.OTHER
                
                # Safely parse severity with fallback to INFO
                try:
                    severity = RiskSeverity(risk_data["severity"].lower())
                except ValueError:
                    severity = RiskSeverity.INFO
                
                risk = Risk(
                    category=category,
                    severity=severity,
                    title=risk_data["title"],
                    description=risk_data["description"],
                    location=risk_data.get("location"),
                    recommendation=risk_data.get("recommendation")
                )
                risks.append(risk)
            
            return RiskIdentificationResponse(risks=risks)
            
        except (json.JSONDecodeError, KeyError) as e:
            return RiskIdentificationResponse(
                risks=[
                    Risk(
                        category=RiskCategory.OTHER,
                        severity=RiskSeverity.INFO,
                        title="Risk Analysis Error",
                        description=f"Failed to parse risk analysis response: {str(e)}",
                        location=None,
                        recommendation="Review document manually or retry analysis"
                    )
                ]
            )

    async def identify_risks_async(self, request: RiskIdentificationRequest) -> RiskIdentificationResponse:        
        system_prompt = ChatMessage(
            role="system", 
            content=self._build_system_prompt(request.document_label)
        )

        user_prompt = ChatMessage(
            role="user", 
            content=self._build_user_prompt(request)
        )
        
        response = await self.llm.achat([system_prompt, user_prompt])
        response_text = (response.message.content or "").strip()
        
        return self._parse_llm_response(response_text)
