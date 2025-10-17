# dojo_schema.py
from pydantic import BaseModel
from typing import List

class StudentRecord(BaseModel):
    id: str
    belt_level: str
    progress: dict

class DojoInfo(BaseModel):
    id: str
    name: str
    students: List[StudentRecord] = []
