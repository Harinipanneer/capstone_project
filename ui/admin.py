import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/api/v1/admin/upload"

st.title("📂 Upload Files")

file = st.file_uploader("Upload PDF or TXT", type=["pdf", "txt"])

if st.button("Upload"):
    if file:
        files = {"file": file}
        response = requests.post(API_URL, files=files)

        st.write(response.text)