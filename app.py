import streamlit as st
import vertexai
from orchestrator import PMOrchestrator

# CONFIGURATION - April 2026 Global Standards
PROJECT_ID = "ai-project-manager-2026"
# Using 'global' location prevents regional 404 Model Not Found errors
vertexai.init(project=PROJECT_ID, location="global")

st.set_page_config(page_title="AI PM Master", layout="wide", page_icon="🚀")

st.title("🚀 AI Multi-Agent Project Manager")
st.markdown("### Hackathon Production Build | Gemini 2.5 Family")

goal = st.text_input("Project Goal", placeholder="e.g., Build a decentralized NFT marketplace")

if st.button("Generate Strategy"):
    if goal:
        with st.spinner("🤖 High-reasoning agents are collaborating via Global Endpoint..."):
            try:
                manager = PMOrchestrator(PROJECT_ID)
                result = manager.execute_workflow(goal)
                
                col1, col2 = st.columns([3, 2])
                with col1:
                    st.success("📋 Technical Roadmap")
                    st.table(result['plan']['tasks'])
                with col2:
                    st.warning("⚠️ Risk Assessment")
                    st.markdown(result['risks'])
            except Exception as e:
                st.error(f"Execution Error: {e}")
    else:
        st.warning("Please describe your project first.")
