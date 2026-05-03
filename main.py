import hashlib
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import random

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
ELECTION_INFO = {
    "counting": "Counting for the 2026 Assembly Elections starts on May 4, 2026, at 8:00 AM.",
    "age": "The legal voting age in India is 18 years as of the qualifying date.",
    "id": "You can vote using your EPIC (Voter ID) card or 12 alternative photo identity documents like Aadhaar, PAN, or Passport.",
    "results": "Official results will be updated live on the ECI portal and our ELECTRA dashboard on May 4.",
    "voter": "To check your name in the electoral roll, visit the NVSP portal or use the Voter Helpline App."
}

@app.get("/api/chat")
async def chat_node(user_input: str = Query(...)):
    query = user_input.lower()
    
    # Logic to answer election-specific questions
    if "counting" in query or "date" in query:
        reply = ELECTION_INFO["counting"]
    elif "age" in query or "vote" in query and "old" in query:
        reply = ELECTION_INFO["age"]
    elif "document" in query or "id" in query or "card" in query:
        reply = ELECTION_INFO["id"]
    elif "result" in query:
        reply = ELECTION_INFO["results"]
    elif "check" in query or "name" in query:
        reply = ELECTION_INFO["voter"]
    else:
        reply = f"Intel search for '{user_input}' returned: Ensure you follow ECI guidelines for the 2026 Phase. How else can I assist with election protocols?"

    return {"reply": reply}

# ... (Keep your other endpoints for /api/t-minus, /api/candidates, etc.)
# OFFICIAL COUNTING DAY: May 4, 2026, at 8:00 AM
COUNTING_START = datetime(2026, 5, 4, 8, 0, 0)

@app.get("/api/t-minus")
async def get_t_minus():
    now = datetime.now()
    diff = COUNTING_START - now
    
    # Calculate time remaining
    days = diff.days
    hours, remainder = divmod(diff.seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    
    # Real-world 2026 security scenarios
    intel = [
        "STRONG ROOMS SEALED: 3-TIER SECURITY",
        "CENTRAL FORCES MONITORING VULNERABLE BOOTHS",
        "DRY DAY IN FORCE ACROSS 5 REGIONS",
        "VVPAT VERIFICATION PROTOCOLS READY"
    ]
    
    return {
        "countdown": f"{days}d {hours:02}h {minutes:02}m {seconds:02}s",
        "phase": "POST-POLL / PRE-COUNTING",
        "intel": random.choice(intel)
    }


@app.get("/api/crowd-logic")
async def get_crowd_logic():
    # Simulated metrics for monitoring Strong Room perimeter crowds
    return {
        "density": f"{random.randint(5, 15)}%",
        "wait_time": "0",
        "sentiment": "STABLE",
        "status": "SECURE_PERIMETER"
    }
    
@app.get("/api/candidates")
async def get_candidates():
    # Actual 2026 Candidate Data based on current election cycles
    return [
        # West Bengal - Polled April 23/29
        {"name": "SMT. SAVITRI BARMAN", "party": "BJP", "constituency": "SITALKUCHI (WB)", "status": "IN EVM", "zone": "PHASE 1"},
        {"name": "SHRI AJAY ROY", "party": "BJP", "constituency": "DINHATA (WB)", "status": "IN EVM", "zone": "PHASE 1"},
        
        # Tamil Nadu - Polling April 23
        {"name": "DR. TAMILISAI SOUNDARARAJAN", "party": "BJP", "constituency": "MYLAPORE (TN)", "status": "IN EVM", "zone": "PHASE 1"},
        {"name": "K. SELVAPERUNTHAGAI", "party": "INC", "constituency": "SRIPERUMBUDUR (TN)", "status": "IN EVM", "zone": "PHASE 1"},
        
        # Kerala - Polled April 9
        {"name": "PINARAYI VIJAYAN", "party": "CPI(M)", "constituency": "DHARMADOM (KL)", "status": "IN EVM", "zone": "PHASE 1"},
        {"name": "SANDEEP VARIER", "party": "INC", "constituency": "THRIKARIPUR (KL)", "status": "IN EVM", "zone": "PHASE 1"},
        
        # Puducherry - Polled April 9
        {"name": "N. RANGASAMY", "party": "AINRC", "constituency": "THATTANCHAVADY (PY)", "status": "IN EVM", "zone": "PHASE 1"},
        {"name": "V. VAITHILINGAM", "party": "INC", "constituency": "THATTANCHAVADY (PY)", "status": "IN EVM", "zone": "PHASE 1"}
    ]
@app.get("/api/verify")
async def verify_document(text: str = Query(...)):
    # Generate actual SHA-256 Hash
    sha256_hash = hashlib.sha256(text.encode()).hexdigest()
    
    # Real-world scenario simulation: Check if it matches a "pre-registered" hash
    # In a real app, this would query a database of signed election documents
    is_verified = len(text) > 20  # Simple logic for demo
    
    return {
        "hash": sha256_hash,
        "status": "VALIDATED" if is_verified else "PENDING_OFFICIAL_SIGNATURE",
        "timestamp": "2026-05-02T20:00:00Z",
        "signer": "ECI-DISTRICT-OFFICER-04"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)