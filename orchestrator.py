import json
import re
import logging
import vertexai
from vertexai.generative_models import GenerativeModel
from agents.templates import PLANNER_PROMPT, RISK_ANALYST_PROMPT

class PMOrchestrator:
    def __init__(self, project_id):
        # 2026 STABLE MODELS: 
        # 'gemini-2.5-pro' for complex reasoning
        # 'gemini-2.5-flash' for guaranteed availability
        try:
            self.model = GenerativeModel("gemini-2.5-pro")
            logging.info("Using Gemini 2.5 Pro")
        except:
            self.model = GenerativeModel("gemini-2.5-flash")
            logging.info("Falling back to Gemini 2.5 Flash")

    def clean_json(self, text):
        # Robust JSON extraction for 2026 models
        text = re.sub(r'```json', '', text)
        text = re.sub(r'```', '', text)
        start = text.find("{")
        end = text.rfind("}") + 1
        return text[start:end] if start != -1 else text

    def execute_workflow(self, goal):
        # 1. Generate Plan
        p_prompt = f"{PLANNER_PROMPT}\n\nPROJECT GOAL: {goal}"
        # generate_content is the native stable method
        p_response = self.model.generate_content(p_prompt)
        raw_plan = p_response.text
        
        try:
            plan_json = json.loads(self.clean_json(raw_plan))
        except:
            plan_json = {"tasks": [{"name": "Architecture Review", "days": 2, "dependency": "None"}]}
        
        # 2. Generate Risks
        r_prompt = f"{RISK_ANALYST_PROMPT}\n\nPLAN TO AUDIT: {raw_plan}"
        r_response = self.model.generate_content(r_prompt)
        risks = r_response.text
        
        return {"plan": plan_json, "risks": risks}
