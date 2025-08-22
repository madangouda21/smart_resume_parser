
import streamlit as st
import os
import pandas as pd
import fitz  # PyMuPDF
import docx
import sys
from PIL import Image

# Add project root to sys.path so absolute imports work
parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from backend.parser import parse_resume
from backend.models import ResumeData
from frontend.components import show_resume_data, download_buttons

st.set_page_config(page_title="Smart Resume Parser", layout="wide")

# Construct logo image path and add error handling for loading the image
logo_path = os.path.join(os.path.dirname(__file__), 'assets', 'logo.png')

st.write(f"Logo path exists: {os.path.exists(logo_path)}")
st.write(f"Current working directory: {os.getcwd()}")

try:
    logo = Image.open(logo_path)
    st.image(logo, width=80)
except Exception as e:
    st.error(f"Error loading logo image: {e}")

st.title("Smart Resume Parser")
st.write("Upload your resume for instant parsing and skill extraction.")

def extract_text_from_pdf(file):
    file.seek(0)
    doc = fitz.open(stream=file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def extract_text_from_docx(file):
    file.seek(0)
    document = docx.Document(file)
    text = "\n".join([para.text for para in document.paragraphs])
    return text

uploaded_file = st.file_uploader("Upload PDF/DOCX Resume", type=["pdf", "docx"])

if uploaded_file is not None:
    file_type = uploaded_file.type
    if file_type == "application/pdf":
        text = extract_text_from_pdf(uploaded_file)
    elif file_type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        text = extract_text_from_docx(uploaded_file)
    else:
        st.error("Unsupported file type")
        text = None

    if text:
        summary = parse_resume(text)
        show_resume_data(summary)
        download_buttons(summary)

st.header("Test Resumes Gallery")
test_folder = "backend/test_resumes"
for fname in os.listdir(test_folder):
    st.write(f"- {fname}")