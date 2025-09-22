import requests
import json

BASE_URL = "http://localhost:8000"

def test_create_msme():
    """Test creating a new MSME"""
    data = {
        "legal_name": "Test MSME Pvt Ltd",
        "pan": "ABCDE1234F",
        "gstin": "27ABCDE1234F1Z5",
        "business_type": "Manufacturing"
    }

    response = requests.post(f"{BASE_URL}/msmes", json=data)
    print(f"Create MSME: {response.status_code}")
    if response.status_code == 200:
        msme = response.json()
        print(f"Created MSME ID: {msme['id']}")
        return msme['id']
    else:
        print(f"Error: {response.text}")
        return None

def test_create_verification(msme_id):
    """Test creating a KYC verification"""
    data = {
        "msme_id": msme_id,
        "type": "PAN_VERIFICATION",
        "status": "PENDING"
    }

    response = requests.post(f"{BASE_URL}/kyc/verify", json=data)
    print(f"Create Verification: {response.status_code}")
    if response.status_code == 200:
        verification = response.json()
        print(f"Created Verification ID: {verification['id']}")
    else:
        print(f"Error: {response.text}")

def test_create_bank_summary(msme_id):
    """Test creating a bank summary"""
    data = {
        "msme_id": msme_id,
        "period_month": "2024-01",
        "turnover": 1500000.50,
        "avg_balance": 250000.75,
        "bounces": 2,
        "anomalies_json": {"suspicious_transactions": 0}
    }

    response = requests.post(f"{BASE_URL}/bank/parse", json=data)
    print(f"Create Bank Summary: {response.status_code}")
    if response.status_code == 200:
        bank_summary = response.json()
        print(f"Created Bank Summary ID: {bank_summary['id']}")
    else:
        print(f"Error: {response.text}")

def test_create_score(msme_id):
    """Test creating a score"""
    data = {
        "msme_id": msme_id,
        "version": "v1.0",
        "total_score": 750,
        "band": "A",
        "explanation_json": {"factors": ["good_turnover", "low_bounces"]}
    }

    response = requests.post(f"{BASE_URL}/score", json=data)
    print(f"Create Score: {response.status_code}")
    if response.status_code == 200:
        score = response.json()
        print(f"Created Score ID: {score['id']}")
    else:
        print(f"Error: {response.text}")

def test_get_profile(msme_id):
    """Test getting MSME profile"""
    response = requests.get(f"{BASE_URL}/msmes/{msme_id}/profile")
    print(f"Get Profile: {response.status_code}")
    if response.status_code == 200:
        profile = response.json()
        print(f"Profile has {len(profile['verifications'])} verifications")
        print(f"Profile has {len(profile['bank_summaries'])} bank summaries")
        print(f"Profile has {len(profile['scores'])} scores")
    else:
        print(f"Error: {response.text}")

def test_health_check():
    """Test the health check endpoint"""
    response = requests.get(f"{BASE_URL}/")
    print(f"Health Check: {response.status_code}")
    if response.status_code == 200:
        print(f"Response: {response.json()}")

if __name__ == "__main__":
    print("Testing MSME Loan API endpoints...")
    print("=" * 50)

    # Test health check
    test_health_check()
    print()

    # Create MSME and test all endpoints
    msme_id = test_create_msme()
    if msme_id:
        print()
        test_create_verification(msme_id)
        print()
        test_create_bank_summary(msme_id)
        print()
        test_create_score(msme_id)
        print()
        test_get_profile(msme_id)

    print("\nAll tests completed!")