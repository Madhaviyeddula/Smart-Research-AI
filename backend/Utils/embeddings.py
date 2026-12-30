import os
from openai import OpenAI
from utils.logger import api_logger

# Chat: reads OPENAI_API_KEY and OPENAI_BASE_URL (set both for Groq)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Embeddings: Gemini, because Groq has no embedding model
embed_client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)


def get_embedding(text: str, model="gemini-embedding-001"):
    """Get an embedding vector for text (1536 numbers)."""
    api_logger.debug(f"Embedding text of {len(text)} chars")
    response = embed_client.embeddings.create(input=text, model=model, dimensions=1536)
    return response.data[0].embedding


def call_openai(prompt: str, model: str = None):
    """Chat call used by the agents."""
    model = model or os.getenv("LLM_MODEL", "openai/gpt-oss-20b")
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content
