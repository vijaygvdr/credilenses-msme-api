from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from datetime import datetime

class MSMECreate(BaseModel):
    legal_name: str
    pan: str
    gstin: Optional[str] = None
    business_type: str

class MSMEResponse(BaseModel):
    id: int
    legal_name: str
    pan: str
    gstin: Optional[str]
    business_type: str
    created_at: Optional[datetime]

    class Config:
        from_attributes = True

class VerificationCreate(BaseModel):
    msme_id: int
    type: str
    status: str = "PENDING"
    raw_json: Optional[Dict[str, Any]] = None

class VerificationResponse(BaseModel):
    id: int
    msme_id: int
    type: str
    status: str
    raw_json: Optional[Dict[str, Any]]
    created_at: Optional[datetime]

    class Config:
        from_attributes = True

class BankSummaryCreate(BaseModel):
    msme_id: int
    period_month: str
    turnover: Optional[float] = None
    avg_balance: Optional[float] = None
    bounces: Optional[int] = None
    anomalies_json: Optional[Dict[str, Any]] = None

class BankSummaryResponse(BaseModel):
    id: int
    msme_id: int
    period_month: str
    turnover: Optional[float]
    avg_balance: Optional[float]
    bounces: Optional[int]
    anomalies_json: Optional[Dict[str, Any]]
    created_at: Optional[datetime]

    class Config:
        from_attributes = True

class ScoreCreate(BaseModel):
    msme_id: int
    version: str
    total_score: int
    band: str
    explanation_json: Optional[Dict[str, Any]] = None

class ScoreResponse(BaseModel):
    id: int
    msme_id: int
    version: str
    total_score: int
    band: str
    explanation_json: Optional[Dict[str, Any]]
    created_at: Optional[datetime]

    class Config:
        from_attributes = True

class MSMEProfileResponse(BaseModel):
    msme: MSMEResponse
    verifications: List[VerificationResponse]
    bank_summaries: List[BankSummaryResponse]
    scores: List[ScoreResponse]

    class Config:
        from_attributes = True