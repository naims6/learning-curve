from typing import Literal

from pydantic import BaseModel, Field


class IssueAnalysis(BaseModel):
    issue_id: int

    severity: Literal["critical", "serious", "moderate", "minor"]

    explanation: str

    recommendation: str

    confidence: float = Field(ge=0, le=1)


class AuditReport(BaseModel):
    website_url: str

    total_issues: int

    critical_issues: int

    summary: str

    recommendations: list[str]
