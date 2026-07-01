from pydantic import BaseModel, Field
from typing import List, Optional, Any, Dict

class Provenance(BaseModel):
    field: str
    source: str
    method: str

class Experience(BaseModel):
    company: str
    title: str
    start: Optional[str] = None
    end: Optional[str] = None

class CanonicalProfile(BaseModel):
    candidate_id: str
    full_name: str
    emails: List[str] = []
    phones: List[str] = []
    links: List[str] = []
    experience: List[Experience] = []
    skills: List[Dict[str, Any]] = []  # format: {"name": str, "confidence": float, "sources": List[str]}
    provenance: List[Provenance] = []
    overall_confidence: float = 0.0