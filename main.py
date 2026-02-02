from fastapi import FastAPI
from pydantic import BaseModel
import re

from chat_logic import find_relevant_chunks
from onboarding import (
    handle_onboarding,
    onboarding_complete,
    looks_like_onboarding_input,
)

app = FastAPI()


class ChatRequest(BaseModel):
    message: str


def normalize(text: str) -> str:
    # newline remove
    text = text.replace("\n", " ")

    # multiple spaces collapse
    text = re.sub(r"\s+", " ", text)

    # camelCase split
    text = re.sub(r"([a-z])([A-Z])", r"\1 \2", text)

    return text.strip()


@app.post("/chat")
def chat(req: ChatRequest):
    user_message = req.message.strip()

    # 1️⃣ Onboarding input → handle directly
    if looks_like_onboarding_input(user_message):
        onboarding_reply = handle_onboarding(user_message)
        if onboarding_reply:
            return {"reply": onboarding_reply}

    # 2️⃣ Fetch relevant chunks
    chunks = find_relevant_chunks(user_message)
    chunks = [normalize(c) for c in chunks]

    if not chunks:
        reply = ""
    else:
        # 3️⃣ If user asked about services → bullet format
        if "service" in user_message.lower():
            bullets = []
            for c in chunks:
                if len(bullets) >= 6:
                    break
                clean = re.sub(r"(Services)+", "Services ", c)
                clean = re.sub(r"([a-z])([A-Z])", r"\1 \2", clean)
                bullets.append("- " + clean[:140])

            reply = "Occams Advisory offers:\n" + "\n".join(bullets)
        else:
            # 4️⃣ Otherwise → short summarized text (length cap)
            MAX_CHARS = 700
            reply = ""
            for c in chunks:
                if len(reply) + len(c) > MAX_CHARS:
                    break
                reply += c + " "

    # 5️⃣ Final cleanup + fallback + nudge
    reply = reply.strip()

    # Agar reply blank ho gaya → fallback
    if not reply:
        reply = "I couldn’t find that information on the Occams Advisory website."

    # Agar reply hai → onboarding nudge
    elif not onboarding_complete() and not looks_like_onboarding_input(user_message):
        reply += "\nIf you’d like more personalized help, I can help set up your account. Just tell me your name."

    return {"reply": reply}
