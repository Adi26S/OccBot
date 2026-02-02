import json
import re

def normalize_text(text: str) -> str:
    # remove extra whitespace
    text = re.sub(r"\s+", " ", text)
    return text.strip()

STOPWORDS = {
    "what", "does", "do", "is", "are",
    "the", "a", "an", "of", "and",
    "to", "with", "provide", "provides"
}

with open("knowledge.json", "r", encoding="utf-8") as f:
    data = json.load(f)

CHUNKS = [
    re.sub(r"\s+", " ", c["text"]).strip()
    for c in data["chunks"]
    if len(c["text"].strip()) > 80
]


def clean_question_words(question: str):
    return [
        w.strip("?.!,").lower()
        for w in question.split()
        if w.lower() not in STOPWORDS
    ]


def score_chunk(chunk: str, question_words: list[str]) -> int:
    score = 0
    text = chunk.lower()
    for word in question_words:
        if word in text:
            score += 1
    return score


def find_relevant_chunks(question: str, top_k: int = 3):
    question_words = clean_question_words(question)

    scored = []
    for chunk in CHUNKS:
        score = score_chunk(chunk, question_words)
        if score >= 0:
            scored.append((score, chunk))

    scored.sort(reverse=True, key=lambda x: x[0])
    return [chunk for score, chunk in scored[:top_k]]


merged_chunks = []

