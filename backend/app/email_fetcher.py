

import csv
from datetime import datetime
import os

KEYWORDS = ["support", "query", "request", "help"]
CSV_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../Sample_Support_Emails_Dataset.csv'))

def fetch_and_filter_emails():
	"""
	Load emails from Sample_Support_Emails_Dataset.csv and filter by subject keywords.
	Returns a list of dicts with sender, subject, body, received_at.
	"""
	emails = []
	with open(CSV_PATH, newline='', encoding='utf-8') as csvfile:
		reader = csv.DictReader(csvfile)
		for row in reader:
			subject = row['subject']
			if any(k in subject.lower() for k in KEYWORDS):
				# Parse date
				try:
					received_at = datetime.strptime(row['sent_date'], '%d-%m-%Y %H:%M')
				except Exception:
					received_at = datetime.utcnow()
				emails.append({
					'sender': row['sender'],
					'subject': subject,
					'body': row['body'],
					'received_at': received_at,
				})
	return emails
