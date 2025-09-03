
from pydantic import BaseModel
from typing import Optional, Dict
from datetime import datetime

class Email(BaseModel):
	id: int
	sender: str
	subject: str
	body: str
	received_at: datetime
	sentiment: str
	priority: str
	extracted_info: Dict
	ai_response: Optional[str]
	status: str
