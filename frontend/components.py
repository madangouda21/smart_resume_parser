# frontend/components.py
import streamlit as st
import pandas as pd

def show_resume_data(resume_data):
    st.subheader(f"Name: {resume_data.name}")
    st.write(f"Email: {resume_data.email}")
    st.write(f"Phone: {resume_data.phone}")
    st.markdown("**Skills:** " + ", ".join(resume_data.skills))
    st.markdown("**Education:**")
    edu_df = pd.DataFrame([e.__dict__ for e in resume_data.education])
    st.table(edu_df)
    st.markdown("**Experience:**")
    exp_df = pd.DataFrame([e.__dict__ for e in resume_data.experience])
    st.table(exp_df)

def download_buttons(resume_data):
    import json
    st.download_button("Download as JSON", data=json.dumps(resume_data.__dict__, default=str), file_name="resume.json")
    edu_df = pd.DataFrame([e.__dict__ for e in resume_data.education])
    exp_df = pd.DataFrame([e.__dict__ for e in resume_data.experience])
    st.download_button("Download Education as CSV", data=edu_df.to_csv(index=False), file_name="education.csv")
    st.download_button("Download Experience as CSV", data=exp_df.to_csv(index=False), file_name="experience.csv")
