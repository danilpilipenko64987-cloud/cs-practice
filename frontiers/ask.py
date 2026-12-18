import json
import os
import numpy as np
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL"),
)

EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL")
LLM_MODEL = os.getenv("LLM_MODEL")
QUERY_PREFIX = os.getenv("QUERY_PREFIX", "")
DOCUMENT_PREFIX = os.getenv("DOCUMENT_PREFIX", "")

def cosine_similarity(a: list[float], b: list[float]) -> float:
    a = np.array(a)
    b = np.array(b)
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

def get_embedding(text: str, is_query: bool = False) -> list[float]:
    prefix = QUERY_PREFIX if is_query else DOCUMENT_PREFIX
    response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=prefix + text,
    )
    return response.data[0].embedding

def find_top_k(query_emb: list[float], records: list[dict], k: int = 3):
    scored = []
    for record in records:
        score = cosine_similarity(query_emb, record["embedding"])
        scored.append((score, record))

    # Сортируем по убыванию сходства
    scored.sort(key=lambda x: x[0], reverse=True)
    return scored[:k]

def call_llm(messages: list[dict]) -> str:
    """Один независимый вызов модели."""
    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=messages,
        temperature=0.3,
    )
    return response.choices[0].message.content

def main():
    # 1. Загружаем индекс
    with open("index.json", "r", encoding="utf-8") as f:
        records = json.load(f)

    print(f"Загружен индекс: {len(records)} фрагментов")

    # 2. Вопрос пользователя
    question = input("\nВведите вопрос: ").strip()
    if not question:
        print("Пустой вопрос")
        return

    # 3. Эмбеддинг вопроса + поиск
    query_emb = get_embedding(question, is_query=True)
    top3 = find_top_k(query_emb, records, k=3)

    print("\n=== Найденные фрагменты ===")
    for i, (score, rec) in enumerate(top3, 1):
        print(f"\n{i}. id={rec['id']}  score={score:.3f}")
        print(f"   source: {rec['source']}")
        print(f"   text: {rec['text'][:300]}{'...' if len(rec['text']) > 300 else ''}")

    # 4. Готовим два независимых запроса

    # Инструкция (можешь подправить)
    system_prompt = (
        "Ты помощник, который отвечает на вопросы по игре Risk of Rain 2, "
        "в частности по персонажу Engineer. "
        "Если тебе даны фрагменты документов, опирайся только на них и указывай id фрагмента, "
        "из которого взял информацию. Если сведений не хватает — прямо скажи об этом. "
        "Если фрагментов нет — отвечай по своим знаниям."
    )

    # --- Вариант С RAG ---
    fragments_text = "\n\n".join(
        f"[{rec['id']}] {rec['text']}" for score, rec in top3
    )

    messages_with_rag = [
        {"role": "system", "content": system_prompt},
        {
            "role": "user",
            "content": (
                f"Вопрос: {question}\n\n"
                f"Фрагменты из базы знаний:\n{fragments_text}\n\n"
                "Ответь на вопрос, используя эти фрагменты. Ссылайся на id."
            ),
        },
    ]

    # --- Вариант БЕЗ RAG ---
    messages_without_rag = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Вопрос: {question}"},
    ]

    print("\n=== Запрос С RAG (проверяем содержимое) ===")
    print(messages_with_rag[1]["content"][:800], "...")

    answer_rag = call_llm(messages_with_rag)
    answer_no_rag = call_llm(messages_without_rag)

    print("\n" + "=" * 50)
    print("С RAG:")
    print(answer_rag)
    print("\n" + "-" * 50)
    print("Без RAG:")
    print(answer_no_rag)

main()