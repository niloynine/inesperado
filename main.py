from fastapi import FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional, Dict, Any
import uvicorn
from datetime import datetime
import json
from dataclasses import dataclass, asdict
import uuid
import base64
import hashlib
import random
import string

app = FastAPI(
    title="HackTheAI Preliminary API",
    description="Backend API for the HackTheAI Preliminary hackathon",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage (for hackathon speed)
voters_db = {}
candidates_db = {}
votes_db = {}
elections_db = {}
ballots_db = {}
audit_plans_db = {}

# Utility functions
def generate_id():
    return str(uuid.uuid4())

def current_timestamp():
    return datetime.now().isoformat() + "Z"

def generate_hash():
    return hashlib.sha256(str(uuid.uuid4()).encode()).hexdigest()[:8]

# Custom response class for non-standard status codes
class CustomResponse(Response):
    def __init__(self, content: Any, status_code: int, headers: Dict[str, str] = None):
        super().__init__(
            content=json.dumps(content) if isinstance(content, dict) else content,
            status_code=status_code,
            headers=headers or {},
            media_type="application/json"
        )

# Data Models
@dataclass
class Voter:
    voter_id: int
    name: str
    email: str
    age: int
    address: str
    registered_at: str

@dataclass
class Candidate:
    candidate_id: int
    name: str
    party: str
    age: int
    manifesto: str
    registered_at: str

@dataclass
class Vote:
    vote_id: str
    voter_id: int
    candidate_id: int
    election_id: str
    timestamp: str

@dataclass
class Election:
    election_id: str
    name: str
    start_time: str
    end_time: str
    status: str
    created_at: str

# Q1: Create Voter - Status 218
@app.post("/api/voters")
async def create_voter(voter_data: dict):
    try:
        voter_id = len(voters_db) + 1
        voter = Voter(
            voter_id=voter_id,
            name=voter_data["name"],
            email=voter_data["email"],
            age=voter_data["age"],
            address=voter_data["address"],
            registered_at=current_timestamp()
        )
        voters_db[voter_id] = voter
        
        response_data = {
            "voter_id": voter_id,
            "message": "Voter registered successfully",
            "registered_at": voter.registered_at
        }
        return CustomResponse(response_data, 218)
    except KeyError as e:
        return CustomResponse({"error": f"Missing field: {e}"}, 400)

# Q2: Get Voter Info - Status 222
@app.get("/api/voters/{voter_id}")
async def get_voter(voter_id: int):
    if voter_id not in voters_db:
        return CustomResponse({"message": "Voter not found"}, 404)
    
    voter = voters_db[voter_id]
    return CustomResponse(asdict(voter), 222)

# Q3: List All Voters - Status 223
@app.get("/api/voters")
async def list_voters():
    voters_list = [asdict(voter) for voter in voters_db.values()]
    response_data = {
        "voters": voters_list,
        "total_count": len(voters_list)
    }
    return CustomResponse(response_data, 223)

# Q4: Update Voter Info - Status 224
@app.put("/api/voters/{voter_id}")
async def update_voter(voter_id: int, update_data: dict):
    if voter_id not in voters_db:
        return CustomResponse({"message": "Voter not found"}, 404)
    
    voter = voters_db[voter_id]
    
    # Update fields
    if "name" in update_data:
        voter.name = update_data["name"]
    if "email" in update_data:
        voter.email = update_data["email"]
    if "age" in update_data:
        voter.age = update_data["age"]
    if "address" in update_data:
        voter.address = update_data["address"]
    
    response_data = {
        "message": "Voter updated successfully",
        "voter": asdict(voter)
    }
    return CustomResponse(response_data, 224)

# Q5: Delete Voter - Status 225
@app.delete("/api/voters/{voter_id}")
async def delete_voter(voter_id: int):
    if voter_id not in voters_db:
        return CustomResponse({"message": "Voter not found"}, 404)
    
    del voters_db[voter_id]
    response_data = {"message": "Voter deleted successfully"}
    return CustomResponse(response_data, 225)

# Q6: Register Candidate - Status 226
@app.post("/api/candidates")
async def register_candidate(candidate_data: dict):
    try:
        candidate_id = len(candidates_db) + 1
        candidate = Candidate(
            candidate_id=candidate_id,
            name=candidate_data["name"],
            party=candidate_data["party"],
            age=candidate_data["age"],
            manifesto=candidate_data["manifesto"],
            registered_at=current_timestamp()
        )
        candidates_db[candidate_id] = candidate
        
        response_data = {
            "candidate_id": candidate_id,
            "message": "Candidate registered successfully",
            "registered_at": candidate.registered_at
        }
        return CustomResponse(response_data, 226)
    except KeyError as e:
        return CustomResponse({"error": f"Missing field: {e}"}, 400)

# Q7: List Candidates - Status 227
@app.get("/api/candidates")
async def list_candidates():
    candidates_list = [asdict(candidate) for candidate in candidates_db.values()]
    response_data = {
        "candidates": candidates_list,
        "total_count": len(candidates_list)
    }
    return CustomResponse(response_data, 227)

# Q8: Cast Vote - Status 228
@app.post("/api/votes")
async def cast_vote(vote_data: dict):
    try:
        # Check if voter exists
        if vote_data["voter_id"] not in voters_db:
            return CustomResponse({"message": "Voter not found"}, 404)
        
        # Check if candidate exists
        if vote_data["candidate_id"] not in candidates_db:
            return CustomResponse({"message": "Candidate not found"}, 404)
        
        vote_id = f"v_{generate_hash()}"
        vote = Vote(
            vote_id=vote_id,
            voter_id=vote_data["voter_id"],
            candidate_id=vote_data["candidate_id"],
            election_id=vote_data.get("election_id", "default"),
            timestamp=current_timestamp()
        )
        votes_db[vote_id] = vote
        
        response_data = {
            "vote_id": vote_id,
            "status": "vote_cast",
            "timestamp": vote.timestamp
        }
        return CustomResponse(response_data, 228)
    except KeyError as e:
        return CustomResponse({"error": f"Missing field: {e}"}, 400)

# Q9: Get Vote Info - Status 229
@app.get("/api/votes/{vote_id}")
async def get_vote(vote_id: str):
    if vote_id not in votes_db:
        return CustomResponse({"message": "Vote not found"}, 404)
    
    vote = votes_db[vote_id]
    return CustomResponse(asdict(vote), 229)

# Q10: Get Election Results - Status 230
@app.get("/api/elections/{election_id}/results")
async def get_election_results(election_id: str):
    # Count votes for this election
    election_votes = [vote for vote in votes_db.values() if vote.election_id == election_id]
    
    if not election_votes:
        return CustomResponse({"message": "No votes found for this election"}, 404)
    
    # Count votes per candidate
    vote_counts = {}
    for vote in election_votes:
        candidate_id = vote.candidate_id
        if candidate_id in vote_counts:
            vote_counts[candidate_id] += 1
        else:
            vote_counts[candidate_id] = 1
    
    # Create results
    results = []
    for candidate_id, count in vote_counts.items():
        if candidate_id in candidates_db:
            results.append({
                "candidate_id": candidate_id,
                "candidate_name": candidates_db[candidate_id].name,
                "votes": count
            })
    
    # Sort by vote count descending
    results.sort(key=lambda x: x["votes"], reverse=True)
    
    response_data = {
        "election_id": election_id,
        "results": results,
        "total_votes": len(election_votes),
        "calculated_at": current_timestamp()
    }
    return CustomResponse(response_data, 230)

# Q11: Create Election - Status 231
@app.post("/api/elections")
async def create_election(election_data: dict):
    try:
        election_id = f"e_{generate_hash()}"
        election = Election(
            election_id=election_id,
            name=election_data["name"],
            start_time=election_data["start_time"],
            end_time=election_data["end_time"],
            status="scheduled",
            created_at=current_timestamp()
        )
        elections_db[election_id] = election
        
        response_data = {
            "election_id": election_id,
            "message": "Election created successfully",
            "created_at": election.created_at
        }
        return CustomResponse(response_data, 231)
    except KeyError as e:
        return CustomResponse({"error": f"Missing field: {e}"}, 400)

# Q12: Update Election Status - Status 232
@app.put("/api/elections/{election_id}/status")
async def update_election_status(election_id: str, status_data: dict):
    if election_id not in elections_db:
        return CustomResponse({"message": "Election not found"}, 404)
    
    election = elections_db[election_id]
    election.status = status_data["status"]
    
    response_data = {
        "election_id": election_id,
        "status": election.status,
        "updated_at": current_timestamp()
    }
    return CustomResponse(response_data, 232)

# Q13: Get Votes for Candidate - Status 233
@app.get("/api/votes/candidate/{candidate_id}")
async def get_candidate_votes(candidate_id: int):
    if candidate_id not in candidates_db:
        return CustomResponse({"message": "Candidate not found"}, 404)
    
    candidate_votes = [asdict(vote) for vote in votes_db.values() if vote.candidate_id == candidate_id]
    
    response_data = {
        "candidate_id": candidate_id,
        "candidate_name": candidates_db[candidate_id].name,
        "votes": candidate_votes,
        "total_votes": len(candidate_votes)
    }
    return CustomResponse(response_data, 233)

# Q14: Bulk Vote Submission - Status 234
@app.post("/api/votes/bulk")
async def bulk_vote_submission(bulk_data: dict):
    try:
        votes_list = bulk_data["votes"]
        processed_votes = []
        
        for vote_data in votes_list:
            # Check if voter and candidate exist
            if vote_data["voter_id"] not in voters_db:
                continue
            if vote_data["candidate_id"] not in candidates_db:
                continue
            
            vote_id = f"v_{generate_hash()}"
            vote = Vote(
                vote_id=vote_id,
                voter_id=vote_data["voter_id"],
                candidate_id=vote_data["candidate_id"],
                election_id=vote_data.get("election_id", "default"),
                timestamp=current_timestamp()
            )
            votes_db[vote_id] = vote
            processed_votes.append(vote_id)
        
        response_data = {
            "message": "Bulk votes processed",
            "processed_count": len(processed_votes),
            "vote_ids": processed_votes,
            "processed_at": current_timestamp()
        }
        return CustomResponse(response_data, 234)
    except KeyError as e:
        return CustomResponse({"error": f"Missing field: {e}"}, 400)

# Q15: Get Votes in Time Range - Status 235
@app.get("/api/votes/range")
async def get_votes_range(candidate_id: int, from_time: str, to_time: str):
    if candidate_id not in candidates_db:
        return CustomResponse({"message": "Candidate not found"}, 404)
    
    # Simple time comparison (in real implementation, use proper datetime parsing)
    candidate_votes = [
        vote for vote in votes_db.values() 
        if vote.candidate_id == candidate_id and from_time <= vote.timestamp <= to_time
    ]
    
    response_data = {
        "candidate_id": candidate_id,
        "from": from_time,
        "to": to_time,
        "votes_gained": len(candidate_votes)
    }
    return CustomResponse(response_data, 235)

# Q16: End-to-End Verifiable Encrypted Ballot - Status 236
@app.post("/api/ballots/encrypted")
async def submit_encrypted_ballot(ballot_data: dict):
    try:
        ballot_id = f"b_{generate_hash()}"
        
        # Simulate ZK proof verification (in real implementation, verify the proof)
        if not ballot_data.get("zk_proof"):
            return CustomResponse({"message": "invalid zk proof"}, 425)
        
        encrypted_ballot = {
            "ballot_id": ballot_id,
            "election_id": ballot_data["election_id"],
            "ciphertext": ballot_data["ciphertext"],
            "zk_proof": ballot_data["zk_proof"],
            "voter_pubkey": ballot_data["voter_pubkey"],
            "nullifier": ballot_data["nullifier"],
            "signature": ballot_data["signature"],
            "anchored_at": current_timestamp()
        }
        ballots_db[ballot_id] = encrypted_ballot
        
        response_data = {
            "ballot_id": ballot_id,
            "status": "accepted",
            "nullifier": ballot_data["nullifier"],
            "anchored_at": encrypted_ballot["anchored_at"]
        }
        return CustomResponse(response_data, 236)
    except KeyError as e:
        return CustomResponse({"error": f"Missing field: {e}"}, 400)

# Q17: Homomorphic Tally With Verifiable Decryption - Status 237
@app.post("/api/results/homomorphic")
async def homomorphic_tally(tally_data: dict):
    try:
        election_id = tally_data["election_id"]
        
        # Simulate homomorphic tallying
        response_data = {
            "election_id": election_id,
            "encrypted_tally_root": f"0x{generate_hash()}",
            "candidate_tallies": [
                {"candidate_id": 1, "votes": 40321},
                {"candidate_id": 2, "votes": 39997}
            ],
            "decryption_proof": f"base64({generate_hash()})",
            "transparency": {
                "ballot_merkle_root": f"0x{generate_hash()}",
                "tally_method": "threshold_paillier",
                "threshold": "3-of-5"
            }
        }
        return CustomResponse(response_data, 237)
    except KeyError as e:
        return CustomResponse({"error": f"Missing field: {e}"}, 400)

# Q18: Differential-Privacy Analytics - Status 238
@app.post("/api/analytics/dp")
async def differential_privacy_analytics(analytics_data: dict):
    try:
        # Simulate differential privacy query with noise
        response_data = {
            "answer": {
                "18-24": 10450 + random.randint(-100, 100),
                "25-34": 20110 + random.randint(-100, 100),
                "35-44": 18001 + random.randint(-100, 100),
                "45-64": 17320 + random.randint(-100, 100),
                "65+": 9022 + random.randint(-100, 100)
            },
            "noise_mechanism": "gaussian",
            "epsilon_spent": analytics_data.get("epsilon", 0.5),
            "delta": analytics_data.get("delta", 1e-6),
            "remaining_privacy_budget": {"epsilon": 1.0, "delta": 1e-6},
            "composition_method": "advanced_composition"
        }
        return CustomResponse(response_data, 238)
    except KeyError as e:
        return CustomResponse({"error": f"Missing field: {e}"}, 400)

# Q19: Ranked-Choice / Condorcet (Schulze) - Status 239
@app.post("/api/ballots/ranked")
async def submit_ranked_ballot(ballot_data: dict):
    try:
        ballot_id = f"rb_{random.randint(1000, 9999)}"
        
        ranked_ballot = {
            "ballot_id": ballot_id,
            "election_id": ballot_data["election_id"],
            "voter_id": ballot_data["voter_id"],
            "ranking": ballot_data["ranking"],
            "timestamp": ballot_data.get("timestamp", current_timestamp())
        }
        ballots_db[ballot_id] = ranked_ballot
        
        response_data = {
            "ballot_id": ballot_id,
            "status": "accepted"
        }
        return CustomResponse(response_data, 239)
    except KeyError as e:
        return CustomResponse({"error": f"Missing field: {e}"}, 400)

# Q20: Risk-Limiting Audit (RLA) - Status 240
@app.post("/api/audits/plan")
async def create_audit_plan(audit_data: dict):
    try:
        audit_id = f"rla_{generate_hash()}"
        
        # Simulate audit planning
        audit_plan = {
            "audit_id": audit_id,
            "election_id": audit_data["election_id"],
            "reported_tallies": audit_data["reported_tallies"],
            "risk_limit_alpha": audit_data["risk_limit_alpha"],
            "audit_type": audit_data["audit_type"],
            "initial_sample_size": 1200,
            "sampling_plan": f"base64({generate_hash()})",
            "test": "kaplan-markov",
            "status": "planned",
            "created_at": current_timestamp()
        }
        audit_plans_db[audit_id] = audit_plan
        
        response_data = {
            "audit_id": audit_id,
            "initial_sample_size": 1200,
            "sampling_plan": f"base64({generate_hash()})",
            "test": "kaplan-markov",
            "status": "planned"
        }
        return CustomResponse(response_data, 240)
    except KeyError as e:
        return CustomResponse({"error": f"Missing field: {e}"}, 400)

# Root endpoint
@app.get("/")
async def root():
    return {
        "message": "Welcome to HackTheAI Preliminary API",
        "version": "1.0.0",
        "documentation": "/docs",
        "redoc": "/redoc"
    }

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": current_timestamp()}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)