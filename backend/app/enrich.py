
import re
from . import ml_utils

def process_email(email):
	"""
	Enrich email with sentiment, priority, extracted info, and status.
	"""
	sentiment = ml_utils.analyze_sentiment(email["body"])
	priority = ml_utils.detect_priority(email["subject"], email["body"])
	extracted_info = ml_utils.extract_info(email["body"])
	email["sentiment"] = sentiment
	email["priority"] = priority
	email["extracted_info"] = extracted_info
	email["ai_response"] = None
	email["status"] = "pending"
	return email
