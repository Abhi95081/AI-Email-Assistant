# AI Email Assistant 📧🤖

An **AI-Powered Communication Assistant** that automates email management for modern organizations. It intelligently filters, categorizes, prioritizes, and generates contextual auto-responses for support-related emails while providing a **user-friendly dashboard** to review and manage responses.

---

## 🚀 Features

* **Email Retrieval & Filtering**: Fetch emails via Gmail/Outlook/IMAP APIs and filter those containing support-related keywords (e.g., *Support, Query, Request, Help*).
* **Categorization & Prioritization**:

  * Sentiment Analysis → *Positive, Neutral, Negative*
  * Urgency Detection → *Urgent, Not Urgent*
  * Priority Queue → Urgent emails are processed first.
* **Context-Aware Auto-Responses**:

  * Uses **LLMs (GPT / HuggingFace)** with **RAG (Retrieval-Augmented Generation)**
  * Drafts empathetic, professional, and contextual responses.
* **Information Extraction**:

  * Extracts phone numbers, alternate emails, customer requirements, and sentiment cues.
* **Dashboard (Next.js)**:

  * Displays filtered emails with key details
  * Shows analytics: categories, totals, resolved/pending
  * Interactive graphs & review/edit/send AI responses

---

## 🏗️ Project Structure

```
ai-email-assistant/
├─ backend/
│  ├─ app/
│  │  ├─ main.py             # FastAPI entrypoint
│  │  ├─ ingest.py           # Email ingestion APIs
│  │  ├─ enrich.py           # Categorization & AI enrichment
│  │  ├─ email_fetcher.py    # Gmail/Outlook/IMAP integration
│  │  ├─ db.py               # Database connection
│  │  ├─ models.py           # SQLAlchemy models
│  │  ├─ ml_utils.py         # Sentiment & NLP utilities
│  │  └─ send_mail.py        # Outbound email sender
│  ├─ requirements.txt       # Python dependencies
│  └─ Dockerfile             # Backend container
├─ frontend/
│  ├─ package.json           # React/Next.js dependencies
│  ├─ next.config.js         # Next.js config
│  ├─ pages/
│  │  ├─ index.jsx           # Dashboard home
│  │  ├─ queue.jsx           # Prioritized email queue
│  │  └─ email/[id].jsx      # Email details & draft reply
│  └─ components/
│     ├─ StatsBar.jsx        # Top stats bar
│     ├─ EmailList.jsx       # Email list component
│     └─ DetailsPane.jsx     # Email details & AI draft
├─ docker-compose.yml        # Multi-service orchestration
├─ README.md                 # Documentation
└─ demo_data/
   └─ processed_emails_with_ai_fields.json
```

---

## ⚙️ Tech Stack

* **Backend**: Python, FastAPI, SQLAlchemy, IMAP/Gmail/Graph API
* **Frontend**: Next.js (React), TailwindCSS, Recharts
* **NLP/AI**: OpenAI GPT, HuggingFace Transformers (DistilBERT, T5, etc.)
* **Database**: PostgreSQL / SQLite (demo)
* **Deployment**: Docker, Docker Compose

---

## 📊 Dashboard

* 📩 Filtered support emails with sender, subject, body, and time
* ⚡ Priority queue (Urgent first)
* 😀 Sentiment-based color coding
* 📈 Analytics: emails per day, sentiment breakdown, resolved vs pending
* ✍️ Editable AI draft responses with send option

---

## 🛠️ Setup & Installation

### 1. Clone Repository

```bash
git clone https://github.com/your-username/ai-email-assistant.git
cd ai-email-assistant
```

### 2. Run with Docker Compose

```bash
docker-compose up --build
```

* Backend runs on → `http://localhost:8000`
* Frontend runs on → `http://localhost:3000`

### 3. Run Backend (without Docker)

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### 4. Run Frontend (without Docker)

```bash
cd frontend
npm install
npm run dev
```

---

## 📂 Demo Data

Use sample processed emails for quick demo:

```
demo_data/processed_emails_with_ai_fields.json
```

---

## 🎯 Hackathon Timeline

* **Day 1** → Setup Email Fetcher + DB + Dashboard skeleton
* **Day 2** → Sentiment + Urgency models + Priority Queue
* **Day 3** → RAG + AI Draft Replies + Approval Flow
* **Day 4** → Analytics + Final Demo

---

## 📌 Future Enhancements

* SLA timers & escalation workflows
* Integration with CRMs (Zendesk, Freshdesk)
* Fine-tuned domain-specific LLMs
* Voice-to-email support

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you would like to change.

---

## 📜 License

MIT License © 2025
