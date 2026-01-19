# AI Workflow Runner  
**MiniMax M2 & DevStral Small 2 – Automatic Model Chaining**

**Owner:** Bhagirath Joshi  

---

## 1. Project Overview

**AI Workflow Runner** is a lightweight internal AI tool that demonstrates **automatic orchestration of multiple AI models behind the scenes**.  
The system uses **MiniMax M2** as the primary reasoning model and **DevStral Small 2** as a refinement and fallback model.

The user interacts with a **single input and a single output**, while the backend automatically manages model execution, chaining, and fallback logic without any user intervention.

This project was developed as part of an internship assignment for an AI startup.

---

## 2. Key Objectives

- Integrate **MiniMax M2** and **DevStral Small 2**
- Implement **automatic output chaining**
- Ensure **no manual model selection** in the UI
- Handle **model failures gracefully**
- Build a **production-style internal AI tool**, not a chatbot
- Maintain **clean architecture and observability**

---

## 3. Tech Stack

| Layer | Technology |
|----|----|
| Frontend | Streamlit |
| Backend | FastAPI |
| Language | Python 3.10+ |
| Model APIs | MiniMax (Anthropic-compatible), Mistral (DevStral Small 2) |
| HTTP Client | httpx |
| Retry Logic | tenacity |
| Config Management | pydantic-settings |
| Deployment Target | Streamlit Cloud |

---

## 4. High-Level Architecture
User Input (Streamlit) - FastAPI Backend - Orchestrator - MiniMax M2 (Primary) - DevStral Small 2 (Refinement or Fallback) - Final Output to UI


All model chaining decisions happen **internally**.  
The user never selects models or sees intermediate outputs.

---

## 5. Automatic Model Chaining Logic

The system implements **deterministic automatic chaining**:

### Normal Execution Path
1. User submits a prompt  
2. **MiniMax M2** generates the primary reasoning output  
3. **DevStral Small 2** refines and structures MiniMax’s output  
4. Final result is returned to the user  

### Fallback Execution Path
1. User submits a prompt  
2. **MiniMax M2 fails** (e.g., insufficient credits)  
3. The orchestrator **automatically detects the failure**  
4. **DevStral Small 2 directly answers the original prompt**  
5. Final result is returned to the user  

This ensures:
- The workflow never breaks  
- The UI remains consistent  
- The system remains usable even when MiniMax is unavailable  

---

## 6. Why DevStral Small 2 Is Used This Way

DevStral Small 2 is optimized for:
- Code understanding
- Text transformation
- Structured refinement

Therefore:
- When MiniMax succeeds → DevStral refines the output  
- When MiniMax fails → DevStral acts as a fallback generator  

This is a deliberate and documented architectural decision.

---

## 7. Execution Metadata & Observability

The backend returns execution metadata along with the final output:

```json
{
  "final_output": "...",
  "execution": {
    "minimax": "failed",
    "devstral": "fallback"
  }
}
```

The frontend uses this metadata to display accurate workflow details, instead of inferring behavior from generated text.

---

## 8. User Interface Design

- Single input text area  
- Single **“Run Workflow”** button  
- Clean final output display  
- Optional **Workflow Details** panel  
- No model selection  
- No internal error noise  

The UI intentionally hides orchestration complexity unless expanded.

---

## 9. Handling Errors During Development

During development, several real-world issues were encountered and resolved:

### 9.1 Missing Dependencies
- Backend failed due to missing `anthropic` SDK  
- Fixed by installing it and adding it to `requirements.txt`

### 9.2 Virtual Environment Mismatch (Windows)
- `uvicorn` was running outside the virtual environment  
- Fixed by running:
  ```bash
  python -m uvicorn backend.app.main:app --reload

### 9.3 Pydantic v2 Migration Error

- BaseSettings was moved to pydantic-settings

- Fixed by updating imports and dependencies

### 9.4 Backend Not Reachable

- Streamlit showed Connection refused

- Root cause: backend crashing before binding the port

- Fixed by resolving startup exceptions

### 9.5 Incorrect UI Execution Detection

- UI initially inferred model execution from output text

- Fixed by returning explicit execution metadata from the backend

## 10. Scira & DeepSeek APIs (Removed Intentionally)

Initially, Scira and DeepSeek APIs were integrated as auxiliary models.

Later, an official clarification email stated that:

> Scira and DeepSeek were mentioned by mistake and should not be used.

### Action Taken

- All Scira and DeepSeek code was cleanly removed  
- Configuration was simplified  
- Orchestrator was refactored to use only MiniMax M2 and DevStral Small 2  

This change was intentional and fully aligned with the updated requirements.

---

## 11. Environment Variables & Security

API keys are never hardcoded.

### `.env.example`
```env
ANTHROPIC_BASE_URL=https://api.minimax.io/anthropic
ANTHROPIC_API_KEY=your_minimax_api_key

MISTRAL_API_KEY=your_mistral_api_key
```
## 12. Local Setup Instructions

### Prerequisites

- Python 3.10 or 3.11  
- Git  
- Virtual environment support  

### Setup
```bash
git clone <repository-url>
cd project_root

python -m venv .venv
.venv\Scripts\activate

pip install -r backend/requirements.txt
pip install -r frontend/requirements.txt

### Run Backend
python -m uvicorn backend.app.main:app --reload

### Run Frontend
streamlit run frontend/streamlit_app.py
```
## 13. Deployment (Streamlit Cloud)

- Backend runs as a service  
- Streamlit Cloud hosts the frontend  
- Environment variables are configured via the Streamlit Cloud dashboard  
- The same `.env.example` structure is reused  

## 14. Design Philosophy

- Simplicity over complexity  
- Automatic orchestration  
- Fail-safe behavior  
- Clear separation of concerns  
- Production-style observability  
- Clean, minimal UI  
