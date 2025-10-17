# media_schema.py
from pydantic import BaseModel
from typing import Optional

class MediaItem(BaseModel):
    id: str
    owner_id: str
    title: str
    duration_seconds: Optional[int]
    tags: list = []
