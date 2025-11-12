from pydantic import BaseModel
from src.core.risk import Risk


class RiskIdentificationResponse(BaseModel):
    risks: list[Risk]
    
    @property
    def critical_risks(self) -> list[Risk]:
        return [r for r in self.risks if r.severity == "critical"]
    
    @property
    def high_risks(self) -> list[Risk]:
        return [r for r in self.risks if r.severity == "high"]
    
    @property
    def total_risk_count(self) -> int:
        return len(self.risks)
