# GitaMind

GitaMind is a multi-agent mindfulness and productivity system designed to help users manage tasks and mitigate burnout using Vedic philosophy. It integrates clinical psychological frameworks (CBT/ACT) disguised as ancient wisdom, orchestrated by the **Google Agent Development Kit (ADK)**.

## Core Architecture

GitaMind uses a modern, robust architecture to deliver a seamless mindfulness experience:

### 1. Multi-Agent Pipeline (Google ADK)
The backend features a three-agent `SequentialAgent` pipeline:
- **Supervisor Agent**: Triages user input into emotional and psychological categories.
- **Sarthi Agent**: Acts as the knowledge guide, retrieving relevant Bhagavad Gita verses using **ChromaDB RAG**.
- **Guru Agent**: The primary orchestrator that empathizes with the user and commands the frontend UI state.

### 2. Scaffolded Journaling
Intercepts acute anxiety triggers with structured reflection frameworks:
- **Karma-Phala Split**: A dual-column journaling interface (Action vs. Outcome) based on Chapter 2, Verse 47 of the Gita. It helps users separate their effort from the external result to mitigate rumination.

### 3. Model Context Protocol (MCP)
GitaMind utilizes a custom-built local **MCP Workspace Server** to securely handle external integrations:
- **Google Docs**: Automatically synthesizes and saves meditative journal entries.
- **Google Calendar**: Blocks off recovery and focus time to prevent burnout on the fly.

### 4. Dual-Mode Execution
- **Mock Mode**: Instantaneous simulated responses for rapid UI/UX development and testing. Toggled via the **"Toggle Mock"** button in the chat interface.
- **Real Mode**: Authentic Google ADK pipeline execution using **Gemini 1.5 Flash** (via `gemini-flash-latest`). This mode leverages the three-agent sequence and local vector RAG.

---

## Stability Features
- **Author Filtering**: Prevents output contamination by isolating the Guru Agent's response from intermediate agent logs.
- **Keyword Session IDs**: Uses strictly keyword-only session management as required by the ADK framework.
- **Absolute MCP Pathing**: Ensures the Workspace server consistently identifies the project virtual environment.

---

## Requirements

1. **Python 3.10+** (Backend & ADK Agent logic)
2. **Node.js 18+ & npm** (Next.js Frontend)
3. **Google Gemini API Key** (Required for "Real Mode")

---

## How to Run

### 1. Backend Setup
```bash
cd agent-api
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure Environment
Create an `agent-api/.env` file:
```bash
GEMINI_API_KEY="your-gemini-api-key"
```

### 3. Frontend Setup
```bash
cd web
npm install
```

### 4. Start the Application
From the project root:
```bash
bash run.sh
```

### 5. Run Backend Diagnostics
To verify the real ADK pipeline without the frontend:
```bash
cd agent-api
export GEMINI_API_KEY="your-key"
./.venv/bin/python3 test_demo.py
```

- **Frontend**: `http://localhost:3000`
- **Backend API**: `http://127.0.0.1:8000`

---

## Key Technologies
- **Frontend**: Next.js 15, React 19, TailwindCSS v4, Framer Motion, Lucide React.
- **Backend**: FastAPI, Google Agent Development Kit (ADK), Pydantic.
- **Database**: ChromaDB (Vector Store for RAG).
- **Protocol**: Model Context Protocol (MCP) for tool coordination.
