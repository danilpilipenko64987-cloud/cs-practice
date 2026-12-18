import json
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL"),
)
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL")

def get_embeddings(texts: list[str]) -> list[list[float]]:
    prefixed = [text for text in texts]
    response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=prefixed,
    )
    embeddings = [None] * len(texts)
    for item in response.data:
        embeddings[item.index] = item.embedding
    return embeddings

def main():
    with open('corpus.json', 'r', encoding='utf-8') as f:
        corpus = json.load(f)
    texts = [record['text'] for record in corpus]
    embeddings = get_embeddings(texts)
    for record, emb in zip(corpus, embeddings):
        record['embedding'] = emb
    with open('index.json', 'w', encoding='utf-8') as f:
        json.dump(corpus, f, ensure_ascii=False, indent=2)

main()