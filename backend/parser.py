# backend/parser.py
import spacy
import re
from backend.utils import clean_text
from backend.models import ResumeData, Education, Experience

nlp = spacy.load("en_core_web_sm")

def extract_contact(text):
    email = re.findall(r'\b[\w.-]+?@\w+?\.\w+?\b', text)
    phone = re.findall(r'\b\d{10}\b', text)
    return (email[0] if email else "", phone if phone else "")

def extract_skills(text):
    skills_keywords = ["python", "java", "excel", "sql", "communication", "leadership"]
    skills = []
    for skill in skills_keywords:
        if skill.lower() in text.lower():
            skills.append(skill.title())
    return skills

def extract_education(text):
    matches = re.findall(r'(Bachelor|Master|PhD|B\.Sc|M\.Sc|BTech|MTech).*?(?:at|from)?\s+([\w\s]+)\s+(\d{4})', text, re.I)
    return [Education(institute=m[1], degree=m, year=m[9]) for m in matches]

def extract_experience(text):
    exp_pattern = re.compile(r'(?:Company|Employer):\s*([\w\s]+).*?(?:Role|Position):\s*([\w\s]+).*?(?:Duration):\s*([\w\s\-]+)(?:.*?(?:Description):\s*([\w\s,.]+))?', re.I)
    matches = exp_pattern.findall(text)
    return [Experience(company=m[0], role=m[10], duration=m[9], description=m[11]) for m in matches]

def parse_resume(text, name="Unknown"):
    cleaned = clean_text(text)
    email, phone = extract_contact(cleaned)
    skills = extract_skills(cleaned)
    education = extract_education(cleaned)
    experience = extract_experience(cleaned)

    return ResumeData(
        name=name,
        email=email,
        phone=phone,
        skills=skills,
        education=education,
        experience=experience
    )
