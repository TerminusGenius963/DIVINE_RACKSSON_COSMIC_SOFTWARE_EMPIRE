# analytics_schema.py
from pydantic import BaseModel
from typing import Dict

class AnalyticsRecord(BaseModel):
    id: str
    metrics: Dict[str, float]
    timestamp: int
