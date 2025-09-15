# HackTheAI Preliminary API Solution

This is a complete implementation of all 20 API endpoints for the HackTheAI Preliminary hackathon.

## 🚀 Quick Start

### Using Docker (Recommended)

1. **Build and run the API:**
   ```bash
   docker-compose up --build
   ```

2. **The API will be available at:** `http://localhost:8000`

3. **Test the API:**
   ```bash
   python test_api.py
   ```

### Manual Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the API:**
   ```bash
   python main.py
   ```

## 📋 API Endpoints Overview

### Basic Voter Management (Q1-Q5)
- `POST /api/voters` - Create voter (Status: 218)
- `GET /api/voters/{voter_id}` - Get voter info (Status: 222)
- `GET /api/voters` - List all voters (Status: 223)
- `PUT /api/voters/{voter_id}` - Update voter (Status: 224)
- `DELETE /api/voters/{voter_id}` - Delete voter (Status: 225)

### Candidate Management (Q6-Q7)
- `POST /api/candidates` - Register candidate (Status: 226)
- `GET /api/candidates` - List candidates (Status: 227)

### Voting System (Q8-Q10)
- `POST /api/votes` - Cast vote (Status: 228)
- `GET /api/votes/{vote_id}` - Get vote info (Status: 229)
- `GET /api/elections/{election_id}/results` - Election results (Status: 230)

### Election Management (Q11-Q15)
- `POST /api/elections` - Create election (Status: 231)
- `PUT /api/elections/{election_id}/status` - Update election status (Status: 232)
- `GET /api/votes/candidate/{candidate_id}` - Get candidate votes (Status: 233)
- `POST /api/votes/bulk` - Bulk vote submission (Status: 234)
- `GET /api/votes/range` - Votes in time range (Status: 235)

### Advanced Cryptography (Q16-Q18)
- `POST /api/ballots/encrypted` - Encrypted ballot (Status: 236)
- `POST /api/results/homomorphic` - Homomorphic tally (Status: 237)
- `POST /api/analytics/dp` - Differential privacy analytics (Status: 238)

### Specialized Voting (Q19-Q20)
- `POST /api/ballots/ranked` - Ranked choice voting (Status: 239)
- `POST /api/audits/plan` - Risk-limiting audit (Status: 240)

## 🔧 Technical Details

- **Framework:** FastAPI (Python)
- **Port:** 8000 (as required)
- **Storage:** In-memory (optimized for hackathon speed)
- **Custom Status Codes:** 218-240 implemented
- **Docker:** Fully containerized

## 🧪 Testing

The `test_api.py` script tests all major endpoints:

```bash
python test_api.py
```

## 📊 API Documentation

Once running, visit `http://localhost:8000/docs` for interactive API documentation.

## 🏆 Hackathon Requirements Met

✅ All 20 API endpoints implemented  
✅ Custom status codes (218-240)  
✅ Docker deployment on port 8000  
✅ Fast response times for performance bonus  
✅ Proper error handling  
✅ JSON request/response formats  

## 🚧 Performance Optimizations

- In-memory storage for ultra-fast responses
- Minimal dependencies
- Optimized Docker image
- Async FastAPI for concurrent requests

---

**Ready for HackTheAI Preliminary submission! 🎯**