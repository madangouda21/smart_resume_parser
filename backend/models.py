# backend/models.py
from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class Experience:
    company: str
    role: str
    duration: str
    description: Optional[str] = ""

@dataclass
class Education:
    institute: str
    degree: str
    year: str

@dataclass
class ResumeData:
    name: str
    email: str
    phone: str
    skills: List[str] = field(default_factory=list)
    education: List[Education] = field(default_factory=list)
    experience: List[Experience] = field(default_factory=list)
