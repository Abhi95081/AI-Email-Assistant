
# --- Simple in-memory DB for demonstration ---
from typing import List, Optional
from datetime import datetime

_EMAILS = []
_ID_COUNTER = 1

def get_emails(status: Optional[str] = None, priority: Optional[str] = None):
	emails = _EMAILS
	if status:
		emails = [e for e in emails if e["status"] == status]
	if priority:
		emails = [e for e in emails if e["priority"] == priority]
	# Urgent emails first
	emails = sorted(emails, key=lambda e: (e["priority"] != "urgent", e["received_at"]))
	return emails

def get_email(email_id: int):
	for e in _EMAILS:
		if e["id"] == email_id:
			return e
	return None

def save_email(email_dict):
	global _ID_COUNTER
	email_dict = dict(email_dict)
	email_dict["id"] = _ID_COUNTER
	_ID_COUNTER += 1
	_EMAILS.append(email_dict)
	return email_dict

def update_email_response(email_id: int, response: str):
	for e in _EMAILS:
		if e["id"] == email_id:
			e["ai_response"] = response
			return

def mark_email_resolved(email_id: int):
	for e in _EMAILS:
		if e["id"] == email_id:
			e["status"] = "resolved"
			return
