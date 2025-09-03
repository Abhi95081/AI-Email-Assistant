
import re

def analyze_sentiment(text):
	text = text.lower()
	if any(w in text for w in ["not working", "cannot", "immediately", "frustrated", "angry"]):
		return "negative"
	if any(w in text for w in ["thank you", "great", "happy", "satisfied"]):
		return "positive"
	return "neutral"

def detect_priority(subject, body):
	urgent_keywords = ["immediately", "critical", "cannot access", "urgent", "asap"]
	for k in urgent_keywords:
		if k in subject.lower() or k in body.lower():
			return "urgent"
	return "not urgent"

def extract_info(body):
	info = {}
	# Extract phone number
	phone_match = re.search(r"(\+?\d[\d\- ]{7,}\d)", body)
	if phone_match:
		info["phone"] = phone_match.group(1)
	# Extract alternate email
	email_match = re.search(r"[\w\.-]+@[\w\.-]+", body)
	if email_match:
		info["alternate_email"] = email_match.group(0)
	# Extract requirements (simple demo: first sentence)
	info["requirement"] = body.split(".")[0]
	# Sentiment indicators
	info["sentiment_words"] = [w for w in ["immediately", "critical", "cannot", "not working", "frustrated"] if w in body.lower()]
	return info

def generate_ai_response(email):
	# Mock LLM response for demo
	if email["sentiment"] == "negative":
		empathy = "We understand your frustration and apologize for the inconvenience. "
	else:
		empathy = "Thank you for reaching out. "
	product = ""
	if "product" in email["body"].lower():
		product = "regarding your product, "
	response = (
		f"{empathy}We have received your request {product}and our support team will assist you promptly. "
		f"If you have further questions, please let us know."
	)
	return response
