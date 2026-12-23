import sys
from ollama import chat

STYLES = {
    "bullets": "You are a summarizer. Summarize the text in exactly 3 short bullet points.",
    "tweet": "You are a social media writer. Summarize the text as one tweet under 280 characters.",
    "executive": "You are a business analyst. Write a 3-sentence executive summary: the main point, why it matters, and what to do next.",
}

style = sys.argv[1] if len(sys.argv) > 1 else "bullets"

with open("article.txt") as f:
    text = f.read()

response = chat(
    model="llama3.2",
    messages=[
        {"role": "system", "content": STYLES[style]},
        {"role": "user", "content": text},
    ],
    options={"temperature": 0.2},
)

print(f"--- {style} summary ---")
print(response.message.content)