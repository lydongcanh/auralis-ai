from enum import Enum
from pydantic import BaseModel, Field


class RiskSeverity(str, Enum):
    """Risk severity levels."""
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"


class RiskCategory(str, Enum):
    """Categories of risks that can be identified in documents."""
    # Financial risks
    FINANCIAL_MISSTATEMENT = "financial_misstatement"
    LIQUIDITY_ISSUE = "liquidity_issue"
    DEBT_OBLIGATION = "debt_obligation"
    REVENUE_CONCERN = "revenue_concern"
    
    # Legal risks
    CONTRACTUAL_BREACH = "contractual_breach"
    LITIGATION_EXPOSURE = "litigation_exposure"
    COMPLIANCE_VIOLATION = "compliance_violation"
    INTELLECTUAL_PROPERTY = "intellectual_property"
    
    # Operational risks
    OPERATIONAL_CONSTRAINT = "operational_constraint"
    DEPENDENCY_RISK = "dependency_risk"
    TIMELINE_CONCERN = "timeline_concern"
    
    # Governance risks
    GOVERNANCE_ISSUE = "governance_issue"
    CONFLICT_OF_INTEREST = "conflict_of_interest"
    
    # General risks
    AMBIGUITY = "ambiguity"
    MISSING_INFORMATION = "missing_information"
    INCONSISTENCY = "inconsistency"
    OTHER = "other"


class Risk(BaseModel):
    """Represents a single identified risk in a document."""
    category: RiskCategory = Field(description="The category of the risk")
    severity: RiskSeverity = Field(description="The severity level of the risk")
    title: str = Field(description="Brief title of the risk (max 100 chars)")
    description: str = Field(description="Detailed description of the risk and its implications")
    location: str | None = Field(
        default=None, 
        description="Location in document where risk was identified (e.g., 'Section 3.2', 'Page 5')"
    )
    recommendation: str | None = Field(
        default=None,
        description="Suggested action or mitigation strategy"
    )

    class Config:
        use_enum_values = True
