# 🚀 AI Multi-Agent Project Manager 

**The future of autonomous project planning, powered by Gemini 2.5 Pro.**

---

## 🌟 The "Hackathon" Vision
Most project tools are passive. This system is **proactive**. By leveraging a multi-agent orchestration layer on Google Cloud, we've built a "Digital PMO" that doesn't just store tasks—it **generates** them, **audits** them for risk, and **maps** dependencies with human-level reasoning.

### 🧠 Core Innovation
* **Gemini 2.5 Pro reasoning:** Unlike basic LLMs, this model maps complex technical dependencies (e.g., "Tech Stack Selection" must precede "Final Timeline").
* **Multi-Agent Collaboration:** A 'Planner' agent creates the roadmap, while a 'Risk Analyst' agent independently audits it for flaws.
* **Serverless Scale:** Fully containerized on **Cloud Run**, ensuring the judges can access the URL instantly with zero latency.

---

## 🏗️ Architecture

1. **User Interface:** Streamlit (Python) for a responsive, modern dashboard.
2. **Orchestration:** Custom Python logic managing state and agent handoffs.
3. **AI Engine:** Google Vertex AI (Gemini 2.5 Family).
4. **Infrastructure:** Docker containers deployed to GCP Artifact Registry.

---

## 🛠️ Tech Stack
| Component | Technology |
| :--- | :--- |
| **LLM** | Gemini 2.5 Pro & Flash |
| **Platform** | Google Cloud (Vertex AI) |
| **Compute** | Cloud Run |
| **Frontend** | Streamlit |
| **CI/CD** | Google Cloud Build |

---

## 👨‍💻 Developed By
**Abhinaba Prakash**
*Data Annotation Specialist | AI Solutions Architect*

---

> "Automating the boring parts of project management so humans can focus on the building."
