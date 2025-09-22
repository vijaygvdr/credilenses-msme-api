# MSME Loan API

FastAPI application for MSME loan processing with Neon PostgreSQL database.

## Features

- **POST /msmes** - Create new MSME records
- **POST /kyc/verify** - Create KYC verification records (status=PENDING)
- **POST /bank/parse** - Create bank summary records
- **POST /score** - Create score records
- **GET /msmes/{id}/profile** - Get complete MSME profile with all related data

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Copy environment variables:
```bash
cp .env.example .env
```

3. Update the DATABASE_URL in .env with your Neon connection string (already configured)

4. Run the application:
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

## API Documentation

Visit `http://localhost:8000/docs` for interactive Swagger documentation.

## Database Schema

The application uses the following tables:
- `msmes` - Main MSME entity
- `verifications` - KYC verification records
- `bank_summaries` - Bank statement analysis
- `scores` - Credit scoring results

All tables are already created in the Neon database.

## Example Usage

### Create MSME
```bash
curl -X POST "http://localhost:8000/msmes" \
  -H "Content-Type: application/json" \
  -d '{
    "legal_name": "Tech Solutions Pvt Ltd",
    "pan": "ABCDE1234F",
    "gstin": "27ABCDE1234F1Z5",
    "business_type": "Software"
  }'
```

### Create KYC Verification
```bash
curl -X POST "http://localhost:8000/kyc/verify" \
  -H "Content-Type: application/json" \
  -d '{
    "msme_id": 1,
    "type": "PAN_VERIFICATION",
    "status": "PENDING"
  }'
```

### Get MSME Profile
```bash
curl "http://localhost:8000/msmes/1/profile"
```