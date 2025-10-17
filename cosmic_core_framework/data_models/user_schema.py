# user_schema.py
from pydantic import BaseModel, Field
from typing import Optional, List

class UserProfile(BaseModel):
    id: str
    display_name: str
    email: Optional[str]
    life_path: Optional[int]
    subscriptions: List[str] = Field(default_factory=list)
