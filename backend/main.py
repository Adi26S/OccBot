from fastapi import FastAPI
from pydantic import BaseModel

from chat_logic import find_relevant_chunks
from onboarding import handle_onboarding, maybe_nudge, onboarding_complete

app = FastAPI()

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    reply: str


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    user_message = req.message.strip()

    # 1️⃣ Onboarding flow
    onboarding_reply = handle_onboarding(user_message)
    if onboarding_reply:
        return {"reply": onboarding_reply}

    # 2️⃣ Knowledge-based answer
    chunks = find_relevant_chunks(user_message)

    if not chunks:
        reply = "I don’t have that information from Occams Advisory."
    else:
        reply = chunks[0]

    # 3️⃣ Gentle nudge (only once)
    nudge = maybe_nudge()
    if nudge and not onboarding_complete():
        reply = reply + "\n\n" + nudge

    return {"reply": reply}
