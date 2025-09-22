from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload
from database import get_db
from models import MSME, Verification, BankSummary, Score
from schemas import (
    MSMECreate, MSMEResponse,
    VerificationCreate, VerificationResponse,
    BankSummaryCreate, BankSummaryResponse,
    ScoreCreate, ScoreResponse,
    MSMEProfileResponse
)
from datetime import datetime

app = FastAPI(title="MSME Loan API", description="API for MSME loan processing", version="1.0.0")

@app.post("/msmes", response_model=MSMEResponse)
def create_msme(msme: MSMECreate, db: Session = Depends(get_db)):
    """Create a new MSME record"""

    # Check if PAN already exists
    existing_msme = db.query(MSME).filter(MSME.pan == msme.pan).first()
    if existing_msme:
        raise HTTPException(status_code=400, detail="MSME with this PAN already exists")

    db_msme = MSME(
        legal_name=msme.legal_name,
        pan=msme.pan,
        gstin=msme.gstin,
        business_type=msme.business_type,
        created_at=datetime.utcnow()
    )

    db.add(db_msme)
    db.commit()
    db.refresh(db_msme)

    return db_msme

@app.post("/kyc/verify", response_model=VerificationResponse)
def create_verification(verification: VerificationCreate, db: Session = Depends(get_db)):
    """Create a new KYC verification record (status=PENDING by default)"""

    # Check if MSME exists
    msme = db.query(MSME).filter(MSME.id == verification.msme_id).first()
    if not msme:
        raise HTTPException(status_code=404, detail="MSME not found")

    db_verification = Verification(
        msme_id=verification.msme_id,
        type=verification.type,
        status=verification.status,
        raw_json=verification.raw_json,
        created_at=datetime.utcnow()
    )

    db.add(db_verification)
    db.commit()
    db.refresh(db_verification)

    return db_verification

@app.post("/bank/parse", response_model=BankSummaryResponse)
def create_bank_summary(bank_summary: BankSummaryCreate, db: Session = Depends(get_db)):
    """Create a new bank summary record"""

    # Check if MSME exists
    msme = db.query(MSME).filter(MSME.id == bank_summary.msme_id).first()
    if not msme:
        raise HTTPException(status_code=404, detail="MSME not found")

    db_bank_summary = BankSummary(
        msme_id=bank_summary.msme_id,
        period_month=bank_summary.period_month,
        turnover=bank_summary.turnover,
        avg_balance=bank_summary.avg_balance,
        bounces=bank_summary.bounces,
        anomalies_json=bank_summary.anomalies_json,
        created_at=datetime.utcnow()
    )

    db.add(db_bank_summary)
    db.commit()
    db.refresh(db_bank_summary)

    return db_bank_summary

@app.post("/score", response_model=ScoreResponse)
def create_score(score: ScoreCreate, db: Session = Depends(get_db)):
    """Create a new score record"""

    # Check if MSME exists
    msme = db.query(MSME).filter(MSME.id == score.msme_id).first()
    if not msme:
        raise HTTPException(status_code=404, detail="MSME not found")

    db_score = Score(
        msme_id=score.msme_id,
        version=score.version,
        total_score=score.total_score,
        band=score.band,
        explanation_json=score.explanation_json,
        created_at=datetime.utcnow()
    )

    db.add(db_score)
    db.commit()
    db.refresh(db_score)

    return db_score

@app.get("/msmes/{msme_id}/profile", response_model=MSMEProfileResponse)
def get_msme_profile(msme_id: int, db: Session = Depends(get_db)):
    """Get complete MSME profile with all related data"""

    # Get MSME with all related data using joinedload for eager loading
    msme = db.query(MSME).options(
        joinedload(MSME.verifications),
        joinedload(MSME.bank_summaries),
        joinedload(MSME.scores)
    ).filter(MSME.id == msme_id).first()

    if not msme:
        raise HTTPException(status_code=404, detail="MSME not found")

    return MSMEProfileResponse(
        msme=msme,
        verifications=msme.verifications,
        bank_summaries=msme.bank_summaries,
        scores=msme.scores
    )

@app.get("/")
def read_root():
    """Health check endpoint"""
    return {"message": "MSME Loan API is running", "version": "1.0.0"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)