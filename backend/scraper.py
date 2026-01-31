import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime

BASE_URL = "https://www.occamsadvisory.com/"

def scrape_occams():
    response = requests.get(BASE_URL, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    for tag in soup.(["nav", "footer", "header", "aside", "script","style"]):
        tag.decompose()
    
    chunks = []

    for tag in soup.find_all(["nav", "footer", "header", "aside", "script","style"]):
        text = tag.get_text(strip=True)
        
        
        # noise filter
        if len(text) < 40:
            continue

        chunks.append({
            "text": text,
            "source": BASE_URL
        })

    data = {
        "scraped_at": datetime.utcnow().isoformat(),
        "chunks": chunks
    }

    with open("knowledge.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"Scraped {len(chunks)} content chunks.")

if __name__ == "__main__":
    scrape_occams()
