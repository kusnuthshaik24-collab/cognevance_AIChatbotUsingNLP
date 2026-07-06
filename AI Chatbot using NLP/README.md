# 💬 Conversational AI Chatbot System

A full-stack, multi-room conversational AI assistant utilizing a decoupled architecture. The application features a web-based user interface built with Streamlit that communicates dynamically with an independent Flask REST API backend powered by the Google Gen AI SDK.

---

## 🛠️ Tech Stack & Technologies Used

| Layer | Component | Technology / Library | Purpose |
| :--- | :--- | :--- | :--- |
| **Frontend** | Web UI | `Streamlit` | Renders a responsive, session-state-driven chat interface. |
| **Backend** | REST API Engine | `Flask` | Serves as the microservice gateway for processing prompts. |
| **Core AI** | LLM Gateway | `google-genai` SDK | Communicates directly with Google AI Studio. |
| **Model** | Generative Brain | `gemini-2.5-flash` | Processes multi-turn conversation tokens with natural contextual memory. |
| **Networking** | HTTP Requests | `requests` | Handles JSON payload transfers between frontend and backend. |

---

## 🔄 System Architecture & Data Workflow

The application relies on a **stateful UI** coupled with a **stateless API endpoint**. Contextual conversation history is safely maintained within the web app's browser session state memory loop and piped downstream dynamically during active conversation turns.

1. **Session Isolation**: Every individual room generated inside the Streamlit sidebar maps to a unique `UUID v4` string tracking an isolated conversation history array.
2. **Context Delivery**: When a user submits a prompt, the UI bundles all historical chat array elements into the payload body request (`payload = {"message": user_prompt, "history": ...}`).
3. **Array Structure Mapping**: The Flask application intercepts the payload, maps data objects into Google SDK structural `types.Content` elements, and issues a contextual block analysis down to the model.
4. **Interface Re-rendering**: The backend returns the string block response, and Streamlit dynamically draws the incoming markdown data securely.

---

## 🚀 Setup & Execution Guide

### 1. Set Up Environment Keys
Retrieve a developer API key directly from your Google AI Studio Console. Assign the credential variable to your terminal session:

#### PowerShell (Windows):
```powershell
$env:GEMINI_API_KEY="AIzaSyYourActualKeyFromAIStudio..."