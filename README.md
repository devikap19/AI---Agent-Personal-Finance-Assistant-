# 💸 FinanceAI — Conversational Personal Finance Assistant

> A multi-agent AI system that tracks your spending, detects fraud, and guides financial decisions — all through natural language.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=flat&logo=langchain&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=flat&logo=mongodb&logoColor=white)
![Gemini](https://img.shields.io/badge/Google_Gemini-4285F4?style=flat&logo=google&logoColor=white)

---

## 🧠 What It Does

FinanceAI is a conversational finance tracker built on a **LangGraph multi-agent pipeline**. Just type what you spent — the AI handles the rest. No dropdowns, no forms, no friction.

**Core capabilities:**
- 💬 **Natural language expense tracking** — "I spent ₹450 on Zomato"
- 🕵️ **Fraud detection** — flags transactions 3× above your daily average
- 🔁 **Subscription radar** — auto-detects recurring charges (Netflix, Spotify, etc.)
- 📊 **Spending analysis** — category breakdowns, daily trends, month-end predictions
- 🎯 **Goal simulator** — "Can I afford a ₹40,000 phone?" gets a full affordability simulation
- 📸 **OCR receipt scanning** — upload a receipt image, Tesseract extracts the data

---

## 🏗️ Architecture

```
User Message
     │
     ▼
┌─────────────────────┐
│  Conversation Agent │  ← Classifies intent (LLM)
│  (conversation.py)  │    add_expense | analyze | goal | advice
└────────┬────────────┘
         │
    ┌────┴──────────────────────────────────┐
    │                                       │
    ▼                                       ▼
┌──────────────┐   ┌──────────────┐   ┌──────────────┐   ┌──────────────┐
│  Tracking    │   │  Analysis    │   │  Goal        │   │ Recommend-   │
│  Agent       │   │  Agent       │   │  Agent       │   │ ation Agent  │
│ (tracking.py)│   │(analysis.py) │   │  (goal.py)   │   │(recomm...py) │
└──────┬───────┘   └──────┬───────┘   └──────┬───────┘   └──────┬───────┘
       │                  │                  │                  │
       └──────────────────┴──────────────────┴──────────────────┘
                                    │
                                    ▼
                         ┌──────────────────┐
                         │  Assembler Agent │  ← Formats final response
                         │  (assembler.py)  │
                         └──────────────────┘
                                    │
                                    ▼
                            Streamlit UI + MongoDB
```

---

## 🔧 Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| Agent Orchestration | LangGraph |
| Primary LLM | Google Gemini 2.5 Flash |
| Fallback LLM | Groq (Llama 3.1 8B) |
| Database | MongoDB Atlas |
| OCR | Tesseract + Pillow |
| Charts | Plotly |
| Auth | bcrypt + JWT |

---

## 📁 Project Structure

```
financeai/
├── app.py                    # Streamlit landing page
├── pages/
│   ├── 3_Dashboard.py        # Analytics dashboard (charts, metrics)
│   └── 4_Chat.py             # Chat interface
│
├── agents/
│   ├── conversation.py       # Intent classifier
│   ├── tracking.py           # Expense extractor
│   ├── analysis.py           # Spending analyzer
│   ├── goal.py               # Goal/affordability simulator
│   ├── recommendation.py     # Personalized nudges
│   └── assembler.py          # Response formatter
│
├── graph/
│   └── finance_graph.py      # LangGraph pipeline definition
│
├── utils/
│   ├── llm.py                # Gemini → Groq fallback wrapper
│   ├── db.py                 # MongoDB connection
│   ├── auth.py               # Password hashing + JWT
│   ├── ocr.py                # Tesseract OCR utility
│   └── analysis_math.py      # Pure math functions (no LLM deps)
│
├── chat_integration.py       # DB save logic after graph.invoke()
├── graph_test.py             # CLI test for the full graph
├── test.py                   # CLI test for individual agents
├── requirements.txt
└── .env                      # API keys (not committed)
```

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.10+
- MongoDB Atlas account (free tier works)
- Google AI Studio API key (Gemini)
- Groq API key (fallback LLM)
- Tesseract OCR installed on your system

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/financeai.git
cd financeai
```

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

**Full requirements** (expand `requirements.txt` as needed):
```
streamlit
langraph
google-genai
groq
pymongo
python-dotenv
bcrypt
pyjwt
pytesseract
Pillow
plotly
```

### 3. Install Tesseract OCR

| OS | Command |
|---|---|
| Ubuntu/Debian | `sudo apt install tesseract-ocr` |
| macOS | `brew install tesseract` |
| Windows | [Download installer](https://github.com/UB-Mannheim/tesseract/wiki) |

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GROQ_API_KEY=your_groq_api_key_here
MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/
DB_NAME=finance_assistant
JWT_SECRET=your_strong_random_secret_here
```

### 5. Run the app

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`.

---

## 🚀 Usage

### Chat Interface
Navigate to **Chat** and type naturally:

```
"I spent ₹320 on Swiggy for dinner"
→ Records expense, categorizes as food, gives spending nudge

"Analyze my spending this month"
→ Returns category breakdown + month-end prediction

"Can I afford a ₹50,000 laptop?"
→ Simulates against your balance and savings rate

"Am I overspending on food?"
→ Personalized recommendation based on your history
```

### Dashboard
The dashboard page renders:
- Metric cards (total spent, transactions count, largest transaction)
- Category pie chart
- Daily spending trend line
- Fraud alert panel
- Subscription detection list

---

## 🧪 Testing Without the UI

**Test individual agents:**
```bash
python test.py
```

**Test the full LangGraph pipeline:**
```bash
python graph_test.py
```

---

## 🤝 LLM Fallback Logic

The system uses a **primary → fallback** pattern to ensure uptime:

```
Request → Gemini 2.5 Flash (2 attempts)
              ↓ if both fail
         Groq Llama 3.1 8B
              ↓ if fails
         Return error gracefully
```

Every response includes a `provider` field so the UI can show which model answered.

---

## 🔐 Security Notes

- Passwords are hashed with **bcrypt** (never stored in plain text)
- Sessions use **JWT tokens** (24-hour expiry)
- `.env` file is gitignored — never commit API keys
- MongoDB operations use parameterized queries

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

## 🙏 Acknowledgements

- [LangGraph](https://github.com/langchain-ai/langgraph) for the agent orchestration framework
- [Google Gemini](https://ai.google.dev/) for the primary LLM
- [Groq](https://groq.com/) for the ultra-fast fallback inference
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) for receipt scanning
