import uuid
from datetime import datetime

def generate_id():
    return str(uuid.uuid4())

def now():
    return datetime.utcnow().isoformat()

def validate_length(value, max_len):
    if len(value) > max_len:
        raise ValueError(f"Max length {max_len} exceeded")