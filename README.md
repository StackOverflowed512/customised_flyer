# OmniAgent: Highly Configurable Multi-Domain AI Assistant

OmniAgent is a robust, full-stack AI platform designed to deploy specialized, knowledge-aware chat agents for any industry. By combining **LLM-based reasoning** with **dynamic document ingestion**, OmniAgent transforms standard business brochures (PDFs/Text) into an intelligent conversational interface in seconds.

## 🚀 Key Features

*   **Multi-Domain Presets:** Instantly configure agents for 12+ industries (Real Estate, Healthcare, Finance, Tech Support, etc.) using one-click templates.
*   **Dynamic Knowledge Injection:** Upload PDF or Text brochures to give your agent specific product knowledge without any coding or retraining.
*   **Real-time Analytics Dashboard:** Track user engagement, session durations, and interaction topics through a centralized administrative view.
*   **Agentic Reasoning Framework:** Powered by Mistral AI, the agent adapts its persona, tone, and logic based on the selected industry and uploaded context.
*   **Responsive Chat UI:** A modern, premium web interface for both end-users and administrators.
*   **Developer-First API:** Fully documented RESTful endpoints for seamless integration into existing websites or mobile apps.

## 🛠️ Tech Stack

*   **Backend:** Python, FastAPI, Uvicorn
*   **AI/LLM:** Mistral AI, Agentic System Prompting
*   **Frontend:** HTML5, CSS3 (Vanilla), JavaScript (ES6)
*   **Database:** SQLalchemy ORM, SQLite/PostgreSQL
*   **Processing:** PyPDF (Extraction), ReportLab (Generation)
*   **Environment:** Python-dotenv, Git

## 📁 Directory Structure

```text
├── app/
│   ├── core/           # Configuration & App Logic
│   ├── models.py       # Database Schema (SQLAlchemy)
│   ├── services/       # AI Agent & Business Logic
│   └── main.py         # FastAPI Routes & Endpoints
├── data/
│   ├── domain_presets.json    # Industry templates
│   ├── uploads/               # Processing area for PDF brochures
│   └── chat_agent.db          # Local SQLite Database
├── static/             # Frontend assets (HTML, CSS, JS)
├── scripts/            # Utility scripts (e.g., PDF generation)
├── .env                # Environment variables (API Keys)
└── requirements.txt    # Project dependencies
```

## ⚙️ Setup & Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd customised_flyer
```

### 2. Create a Virtual Environment
```bash
python -m venv venv
# Windows
.\venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a `.env` file in the root directory and add your keys:
```env
MISTRAL_API_KEY=your_api_key_here
DATABASE_URL=sqlite:///./data/chat_agent.db
```

### 5. Initialize & Run
```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```
Access the app at `http://localhost:8000`

## 📖 Usage Guide

1.  **Dashboard/Setup:** Select your industry preset from the home screen to instantly configure the agent's persona.
2.  **Upload Knowledge:** In the "Advanced Config" tab, upload a PDF brochure. The system will extract the text and use it as a grounding source for the AI.
3.  **Live Chat:** Interact with the agent in the "Live Chat" tab. Observe how it uses your brochure's data to answer questions.
4.  **Monitor Analytics:** Check the "Analytics" tab to see active sessions and user data collected by the agent.

## 📡 API Documentation

Detailed documentation is available at `/docs` (Swagger UI) or in the [API_DOCUMENTATION.md](API_DOCUMENTATION.md) file.

**Core Endpoints:**
*   `POST /api/chat`: Send/Receive messages.
*   `GET /api/presets`: List available industry templates.
*   `POST /api/config/upload_brochure`: Update knowledge base via PDF.
*   `GET /api/analytics`: Retrieve session and user insights.

---

Built with ❤️ for rapid AI deployment.
