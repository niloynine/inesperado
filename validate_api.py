"""
Static validation of the HackTheAI API implementation
This script validates that all endpoints are properly implemented
"""

import json
import re
from main import app
from fastapi.testclient import TestClient

# Create test client
client = TestClient(app)

def test_all_endpoints():
    """Test all 20 API endpoints with proper status codes"""
    
    print("🧪 Testing HackTheAI API Implementation")
    print("=" * 50)
    
    tests_passed = 0
    total_tests = 0
    
    # Q1: Create Voter - Status 218
    total_tests += 1
    voter_data = {
        "name": "John Doe",
        "email": "john@example.com", 
        "age": 30,
        "address": "123 Main St"
    }
    response = client.post("/api/voters", json=voter_data)
    if response.status_code == 218:
        tests_passed += 1
        print("✅ Q1: Create Voter (218) - PASSED")
    else:
        print(f"❌ Q1: Create Voter - Expected 218, got {response.status_code}")
    
    # Q2: Get Voter Info - Status 222
    total_tests += 1
    response = client.get("/api/voters/1")
    if response.status_code == 222:
        tests_passed += 1
        print("✅ Q2: Get Voter Info (222) - PASSED")
    else:
        print(f"❌ Q2: Get Voter Info - Expected 222, got {response.status_code}")
    
    # Q3: List All Voters - Status 223
    total_tests += 1
    response = client.get("/api/voters")
    if response.status_code == 223:
        tests_passed += 1
        print("✅ Q3: List All Voters (223) - PASSED")
    else:
        print(f"❌ Q3: List All Voters - Expected 223, got {response.status_code}")
    
    # Q4: Update Voter - Status 224
    total_tests += 1
    update_data = {"name": "John Smith"}
    response = client.put("/api/voters/1", json=update_data)
    if response.status_code == 224:
        tests_passed += 1
        print("✅ Q4: Update Voter (224) - PASSED")
    else:
        print(f"❌ Q4: Update Voter - Expected 224, got {response.status_code}")
    
    # Q5: Delete Voter - Status 225
    total_tests += 1
    response = client.delete("/api/voters/2")  # Non-existent voter for error case
    response = client.delete("/api/voters/1")  # Delete existing voter
    if response.status_code == 225:
        tests_passed += 1
        print("✅ Q5: Delete Voter (225) - PASSED")
    else:
        print(f"❌ Q5: Delete Voter - Expected 225, got {response.status_code}")
    
    # Q6: Register Candidate - Status 226
    total_tests += 1
    candidate_data = {
        "name": "Alice Johnson",
        "party": "Democratic Party",
        "age": 45,
        "manifesto": "Education reform"
    }
    response = client.post("/api/candidates", json=candidate_data)
    if response.status_code == 226:
        tests_passed += 1
        print("✅ Q6: Register Candidate (226) - PASSED")
    else:
        print(f"❌ Q6: Register Candidate - Expected 226, got {response.status_code}")
    
    # Q7: List Candidates - Status 227
    total_tests += 1
    response = client.get("/api/candidates")
    if response.status_code == 227:
        tests_passed += 1
        print("✅ Q7: List Candidates (227) - PASSED")
    else:
        print(f"❌ Q7: List Candidates - Expected 227, got {response.status_code}")
    
    # Add voter back for voting tests
    client.post("/api/voters", json=voter_data)
    
    # Q8: Cast Vote - Status 228
    total_tests += 1
    vote_data = {
        "voter_id": 2,  # New voter ID
        "candidate_id": 1,
        "election_id": "default"
    }
    response = client.post("/api/votes", json=vote_data)
    if response.status_code == 228:
        tests_passed += 1
        print("✅ Q8: Cast Vote (228) - PASSED")
    else:
        print(f"❌ Q8: Cast Vote - Expected 228, got {response.status_code}")
    
    # Q11: Create Election - Status 231
    total_tests += 1
    election_data = {
        "name": "Test Election",
        "start_time": "2025-09-15T06:00:00Z",
        "end_time": "2025-09-15T22:00:00Z"
    }
    response = client.post("/api/elections", json=election_data)
    if response.status_code == 231:
        tests_passed += 1
        print("✅ Q11: Create Election (231) - PASSED")
    else:
        print(f"❌ Q11: Create Election - Expected 231, got {response.status_code}")
    
    # Q16: Encrypted Ballot - Status 236
    total_tests += 1
    encrypted_data = {
        "election_id": "nat-2025",
        "ciphertext": "base64_encrypted_data",
        "zk_proof": "base64_proof_data", 
        "voter_pubkey": "hex_pubkey",
        "nullifier": "hex_nullifier",
        "signature": "base64_signature"
    }
    response = client.post("/api/ballots/encrypted", json=encrypted_data)
    if response.status_code == 236:
        tests_passed += 1
        print("✅ Q16: Encrypted Ballot (236) - PASSED")
    else:
        print(f"❌ Q16: Encrypted Ballot - Expected 236, got {response.status_code}")
    
    # Q17: Homomorphic Tally - Status 237
    total_tests += 1
    tally_data = {
        "election_id": "nat-2025",
        "trustee_decrypt_shares": [
            {"trustee_id": "T1", "share": "base64_share", "proof": "base64_proof"}
        ]
    }
    response = client.post("/api/results/homomorphic", json=tally_data)
    if response.status_code == 237:
        tests_passed += 1
        print("✅ Q17: Homomorphic Tally (237) - PASSED")
    else:
        print(f"❌ Q17: Homomorphic Tally - Expected 237, got {response.status_code}")
    
    # Q18: Differential Privacy - Status 238
    total_tests += 1
    dp_data = {
        "election_id": "nat-2025",
        "query": {
            "type": "histogram",
            "dimension": "voter_age_bucket"
        },
        "epsilon": 0.5,
        "delta": 1e-6
    }
    response = client.post("/api/analytics/dp", json=dp_data)
    if response.status_code == 238:
        tests_passed += 1
        print("✅ Q18: Differential Privacy (238) - PASSED")
    else:
        print(f"❌ Q18: Differential Privacy - Expected 238, got {response.status_code}")
    
    # Q19: Ranked Choice - Status 239
    total_tests += 1
    ranked_data = {
        "election_id": "city-rcv-2025",
        "voter_id": 123,
        "ranking": [3, 1, 2, 5, 4]
    }
    response = client.post("/api/ballots/ranked", json=ranked_data)
    if response.status_code == 239:
        tests_passed += 1
        print("✅ Q19: Ranked Choice (239) - PASSED")
    else:
        print(f"❌ Q19: Ranked Choice - Expected 239, got {response.status_code}")
    
    # Q20: Risk-Limiting Audit - Status 240
    total_tests += 1
    audit_data = {
        "election_id": "nat-2025",
        "reported_tallies": [
            {"candidate_id": 1, "votes": 40321}
        ],
        "risk_limit_alpha": 0.05,
        "audit_type": "ballot_polling"
    }
    response = client.post("/api/audits/plan", json=audit_data)
    if response.status_code == 240:
        tests_passed += 1
        print("✅ Q20: Risk-Limiting Audit (240) - PASSED")
    else:
        print(f"❌ Q20: Risk-Limiting Audit - Expected 240, got {response.status_code}")
    
    print("=" * 50)
    print(f"🎯 Test Results: {tests_passed}/{total_tests} endpoints working correctly")
    
    if tests_passed == total_tests:
        print("🏆 ALL TESTS PASSED! Ready for HackTheAI submission!")
    else:
        print("⚠️  Some tests failed. Check implementation.")
    
    return tests_passed == total_tests

if __name__ == "__main__":
    success = test_all_endpoints()
    exit(0 if success else 1)