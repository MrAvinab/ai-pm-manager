import streamlit as st
import requests

API_URL = "https://ai-pm-service-594057255994.us-central1.run.app/run-pm"

st.set_page_config(page_title="AI Project Manager", page_icon="🚀")
st.title("🤖 AI Multi-Agent Project Manager")

with st.form("project_form"):
    goal = st.text_input("Project Goal", placeholder="e.g., Build a mobile fitness app")
    submit = st.form_submit_button("Generate Plan")

if submit and goal:
    with st.spinner("Agents are collaborating..."):
        try:
            response = requests.post(f"{API_URL}?goal={goal}")
            data = response.json()
            col1, col2 = st.columns(2)
            with col1:
                st.header("📋 Project Plan")
                st.json(data.get('plan', {}))
            with col2:
                st.header("⚠️ Risk Analysis")
                st.write(data.get('risks', "No risks identified."))
        except Exception as e:
            st.error(f"Could not connect to Backend: {e}")
