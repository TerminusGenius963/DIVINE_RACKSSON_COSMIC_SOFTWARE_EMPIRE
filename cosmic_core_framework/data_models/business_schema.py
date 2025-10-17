# business_schema.py
from pydantic import BaseModel
from typing import Optional

class BusinessProfile(BaseModel):
    id: str
    name: str
    owner_id: str
    currency: str = 'KES'
    mpesa_enabled: bool = False
