
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime, timedelta
import uvicorn

# Import local modules (to be implemented)
from . import db, models, email_fetcher, enrich, ml_utils, send_mail

app = FastAPI(title="AI Email Assistant Backend")

# Allow CORS for frontend
app.add_middleware(
	CORSMiddleware,
	allow_origins=["*"],
	allow_credentials=True,
	allow_methods=["*"],
	allow_headers=["*"],
)

# --- Pydantic Schemas ---
class EmailInDB(BaseModel):
	id: int
	sender: str
	subject: str
	body: str
	received_at: datetime
	sentiment: str
	priority: str
	extracted_info: dict
	ai_response: Optional[str]
	status: str

class EmailCreate(BaseModel):
	sender: str
	subject: str
	body: str
	received_at: datetime

class AnalyticsResponse(BaseModel):
	total_emails: int
	last_24h: int
	resolved: int
	pending: int
	sentiment_counts: dict
	priority_counts: dict

# --- API Endpoints ---

@app.get("/emails", response_model=List[EmailInDB])
def get_emails(status: Optional[str] = None, priority: Optional[str] = None):
	"""Get all emails, optionally filtered by status or priority."""
	return db.get_emails(status=status, priority=priority)

@app.get("/emails/{email_id}", response_model=EmailInDB)
def get_email(email_id: int):
	email = db.get_email(email_id)
	if not email:
		raise HTTPException(status_code=404, detail="Email not found")
	return email

@app.post("/emails/ingest", response_model=List[EmailInDB])
def ingest_emails():
	"""Fetch and ingest new emails from the mailbox."""
	new_emails = email_fetcher.fetch_and_filter_emails()
	processed = []
	for e in new_emails:
		enriched = enrich.process_email(e)
		db.save_email(enriched)
		processed.append(enriched)
	return processed

@app.post("/emails/{email_id}/respond")
def generate_response(email_id: int):
	email = db.get_email(email_id)
	if not email:
		raise HTTPException(status_code=404, detail="Email not found")
	response = ml_utils.generate_ai_response(email)
	db.update_email_response(email_id, response)
	return {"ai_response": response}

@app.post("/emails/{email_id}/send")
def send_email_response(email_id: int):
	email = db.get_email(email_id)
	if not email or not email["ai_response"]:
		raise HTTPException(status_code=400, detail="No AI response to send")
	send_mail.send(email["sender"], email["ai_response"])
	db.mark_email_resolved(email_id)
	return {"status": "sent"}

@app.get("/analytics", response_model=AnalyticsResponse)
def get_analytics():
	emails = db.get_emails()
	now = datetime.utcnow()
	last_24h = [e for e in emails if e["received_at"] > now - timedelta(hours=24)]
	resolved = [e for e in emails if e["status"] == "resolved"]
	pending = [e for e in emails if e["status"] == "pending"]
	sentiment_counts = {}
	priority_counts = {}
	for e in emails:
		sentiment_counts[e["sentiment"]] = sentiment_counts.get(e["sentiment"], 0) + 1
		priority_counts[e["priority"]] = priority_counts.get(e["priority"], 0) + 1
	return AnalyticsResponse(
		total_emails=len(emails),
		last_24h=len(last_24h),
		resolved=len(resolved),
		pending=len(pending),
		sentiment_counts=sentiment_counts,
		priority_counts=priority_counts,
	)

if __name__ == "__main__":
	uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
