# OccBot – Occams Advisory AI Assistant

A minimal AI onboarding assistant that answers questions about Occams Advisory using locally scraped website data and guides users to complete onboarding.

---

## Features
- Chatbot answers questions grounded in Occams Advisory website content
- User onboarding via chat (Name, Email, Phone)
- Offline-friendly fallback (no external LLM required)
- Safe “unknown” responses (no hallucinations)
- Lightweight FastAPI backend

---

## Tech Stack
- Python
- FastAPI
- Basic keyword retrieval (no external LLM)
- JSON knowledge base
- Vanilla JS frontend

---

## Setup & Run

```bash
pip install -r requirements.txt
uvicorn main:app --reload

User → Frontend → FastAPI Backend
                  ├─ Chat Logic (Keyword Retrieval)
                  ├─ Knowledge JSON (Scraped Data)
                  ├─ Validators (Email/Phone)
                  └─ Onboarding Flow


Scraping Approach

The Occams Advisory website was scraped using a simple HTML parsing script.
Text content was cleaned, deduplicated, and chunked into a local JSON knowledge base used for retrieval.

Grounding Strategy

Instead of an external LLM, a deterministic keyword scoring system is used to:

Avoid hallucinations

Enable offline operation

Protect user privacy

If no relevant content is found, the assistant explicitly states that the information is not available on the website.