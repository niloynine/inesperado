import requests
import json
import time
from datetime import datetime

BASE_URL = "http://localhost:8000"

def test_endpoint(method, endpoint, data=None, expected_status=200):
    """Test an API endpoint and check response"""
    url = f"{BASE_URL}{endpoint}"
    
    try:
        if method.upper() == "GET":
            response = requests.get(url)
        elif method.upper() == "POST":
            response = requests.post(url, json=data)
        elif method.upper() == "PUT":
            response = requests.put(url, json=data)
        elif method.upper() == "DELETE":
            response = requests.delete(url)
        
        print(f"{method.upper()} {endpoint}")
        print(f"Status: {response.status_code} (Expected: {expected_status})")
        print(f"Response: {response.json()}")
        print("-" * 50)
        
        return response.status_code == expected_status
    except Exception as e:
        print(f"Error testing {endpoint}: {e}")
        return False

def run_comprehensive_test():
    """Run comprehensive test of all API endpoints"""
    print("🚀 Starting HackTheAI API Comprehensive Test")
    print("=" * 60)
    
    # Test Q1: Create Voter
    voter_data = {
        "name": "John Doe",
        "email": "john@example.com",
        "age": 30,
        "address": "123 Main St"
    }
    test_endpoint("POST", "/api/voters", voter_data, 218)
    
    # Test Q2: Get Voter Info
    test_endpoint("GET", "/api/voters/1", expected_status=222)
    
    # Test Q3: List All Voters
    test_endpoint("GET", "/api/voters", expected_status=223)
    
    # Test Q4: Update Voter
    update_data = {"name": "John Smith", "age": 31}
    test_endpoint("PUT", "/api/voters/1", update_data, 224)
    
    # Test Q6: Register Candidate
    candidate_data = {
        "name": "Alice Johnson",
        "party": "Democratic Party",
        "age": 45,
        "manifesto": "Education and healthcare reform"
    }
    test_endpoint("POST", "/api/candidates", candidate_data, 226)
    
    # Test Q7: List Candidates
    test_endpoint("GET", "/api/candidates", expected_status=227)
    
    # Test Q8: Cast Vote
    vote_data = {
        "voter_id": 1,
        "candidate_id": 1,
        "election_id": "default"
    }
    test_endpoint("POST", "/api/votes", vote_data, 228)
    
    # Test Q11: Create Election
    election_data = {
        "name": "Presidential Election 2025",
        "start_time": "2025-09-15T06:00:00Z",
        "end_time": "2025-09-15T22:00:00Z"
    }
    test_endpoint("POST", "/api/elections", election_data, 231)
    
    # Test Q16: Encrypted Ballot
    encrypted_ballot_data = {
        "election_id": "nat-2025",
        "ciphertext": "base64(encrypted_data)",
        "zk_proof": "base64(proof_data)",
        "voter_pubkey": "hex(pubkey)",
        "nullifier": "hex(nullifier)",
        "signature": "base64(signature)"
    }
    test_endpoint("POST", "/api/ballots/encrypted", encrypted_ballot_data, 236)
    
    # Test Q19: Ranked Choice
    ranked_ballot_data = {
        "election_id": "city-rcv-2025",
        "voter_id": 123,
        "ranking": [3, 1, 2, 5, 4],
        "timestamp": "2025-09-10T10:15:00Z"
    }
    test_endpoint("POST", "/api/ballots/ranked", ranked_ballot_data, 239)
    
    # Test Q20: Risk-Limiting Audit
    audit_data = {
        "election_id": "nat-2025",
        "reported_tallies": [
            {"candidate_id": 1, "votes": 40321},
            {"candidate_id": 2, "votes": 39997}
        ],
        "risk_limit_alpha": 0.05,
        "audit_type": "ballot_polling",
        "stratification": {"counties": ["A", "B", "C"]}
    }
    test_endpoint("POST", "/api/audits/plan", audit_data, 240)
    
    print("✅ Comprehensive test completed!")

if __name__ == "__main__":
    # Wait a moment for server to start
    time.sleep(2)
    run_comprehensive_test()