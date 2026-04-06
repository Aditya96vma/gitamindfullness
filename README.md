# GitaMind

GitaMind is a multi-agent system designed to help users manage tasks and mitigate burnout using Vedic philosophy. It offers an immersive, modern user interface connected to a backend that orchestrates intelligent agents driven by the Google Agent Development Kit (ADK).

## What We Have Done So Far

- **Monorepo Architecture**: Scaffolded a comprehensive monorepo structure containing both the frontend (`web`) and backend (`agent-api`).
- **Python FastAPI Backend (`agent-api`)**:
  - Implemented a RESTful API using FastAPI.
  - Integrated the **Google Agent Development Kit (ADK)** using the `google-genai` SDK.
  - Set up a highly specific `guru_agent` prompt instructured to return structured JSON responses containing narrative text and dynamic UI elements.
  - Created memory management and session state to retain chat context.
- **Next.js Frontend (`web`)**:
  - Built a responsive modern web application using Next.js 16 (React 19).
  - Designed an immersive UX with TailwindCSS v4, Framer Motion (for fluid animations), and Lucide React icons.
  - Constructed core components: `ChatInterface`, `BottomNav`, and specific tabs like `TodayTab` and `PracticeTab`.
- **End-to-End Connectivity**: 
  - The frontend proxies requests via a Next.js API route (`/api/chat/route.ts`) directly to our FastAPI backend endpoints.
  - Handled structured JSON parsing on the frontend to dynamically render text and interactive suggestion pills.

---

## Requirements

To run this project locally, ensure you have the following installed:

1. **Python 3.10+** (For the FastAPI backend and ADK logic)
2. **Node.js 18+ & npm** (For the Next.js frontend)
3. **Google Gemini API Key** (Required to authenticate with the Gemini models inside the Google ADK)

---

## How to Run

You will need to run the backend and the frontend simultaneously in two separate terminal windows.

### 1. Start the API Backend

Navigate to the backend directory, set up your Python environment, and start the local API server.

```bash
# Navigate to the backend directory
cd agent-api

# Create a virtual environment (optional but recommended)
python3 -m venv .venv

# Activate the virtual environment
# On macOS/Linux:
source .venv/bin/activate
# On Windows:
# .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create a .env file and add your Gemini API Key
echo 'GEMINI_API_KEY="your-api-key-here"' > .env

# Start the uvicorn server
uvicorn main:app --reload
```
The API will run on `http://127.0.0.1:8000`.

### 2. Start the Frontend App

Open a new terminal window, navigate to the frontend directory, install dependencies, and start the Next.js dev server.

```bash
# Navigate to the frontend directory
cd web

# Install node modules
npm install

# Start the Next.js development server
npm run dev
```

The frontend will be available at `http://localhost:3000`. 
Navigating to this URL will present the GitaMind chat interface, and any chat messages sent will be automatically routed to your locally running ADK backend!
