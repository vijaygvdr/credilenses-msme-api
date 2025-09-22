from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class MSME(Base):
    __tablename__ = "msmes"

    id = Column(Integer, primary_key=True, index=True)
    legal_name = Column(String, nullable=False)
    pan = Column(String, nullable=False, unique=True)
    gstin = Column(String, nullable=True)
    business_type = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    verifications = relationship("Verification", back_populates="msme")
    bank_summaries = relationship("BankSummary", back_populates="msme")
    scores = relationship("Score", back_populates="msme")

class Verification(Base):
    __tablename__ = "verifications"

    id = Column(Integer, primary_key=True, index=True)
    msme_id = Column(Integer, ForeignKey("msmes.id"), nullable=False)
    type = Column(String, nullable=False)
    status = Column(String, nullable=False)
    raw_json = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    msme = relationship("MSME", back_populates="verifications")

class BankSummary(Base):
    __tablename__ = "bank_summaries"

    id = Column(Integer, primary_key=True, index=True)
    msme_id = Column(Integer, ForeignKey("msmes.id"), nullable=False)
    period_month = Column(String, nullable=False)
    turnover = Column(Float, nullable=True)
    avg_balance = Column(Float, nullable=True)
    bounces = Column(Integer, nullable=True)
    anomalies_json = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    msme = relationship("MSME", back_populates="bank_summaries")

class Score(Base):
    __tablename__ = "scores"

    id = Column(Integer, primary_key=True, index=True)
    msme_id = Column(Integer, ForeignKey("msmes.id"), nullable=False)
    version = Column(String, nullable=False)
    total_score = Column(Integer, nullable=False)
    band = Column(String, nullable=False)
    explanation_json = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    msme = relationship("MSME", back_populates="scores")