
import json
import os
import math

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL"),
)

EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL")
LLM_MODEL = os.getenv("LLM_MODEL")


def get_embedding(text: str) -> list[float]:
    """Получает embedding одного текста."""
    response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=[text],
    )
    return response.data[0].embedding


def cosine_similarity(a: list[float], b: list[float]) -> float:
    """Вычисляет cosine similarity двух векторов."""
    dot_product = sum(x * y for x, y in zip(a, b))

    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))

    if norm_a == 0 or norm_b == 0:
        return 0.0

    return dot_product / (norm_a * norm_b)


def find_top_chunks(question_embedding: list[float],
                    index: list[dict],
                    top_k: int = 3) -> list[dict]:
    """Находит top_k наиболее похожих фрагментов."""
    scored_chunks = []

    for record in index:
        similarity = cosine_similarity(
            question_embedding,
            record["embedding"]
        )

        scored_chunks.append({
            "record": record,
            "similarity": similarity
        })

    scored_chunks.sort(
        key=lambda item: item["similarity"],
        reverse=True
    )

    return scored_chunks[:top_k]



def ask_llm(question: str, context: str = None) -> str:
    if context:
        print("Длина контекста:", len(context))
        print("Контекст передан в модель.")
    else:
        print("Запрос отправляется без RAG.")
    if context:
        system_prompt = "Ответь кратко по контексту. Если ответа нет, так и скажи."
        user_prompt = f"Контекст:\n{context}\n\nВопрос: {question}"
    else:
        system_prompt = "Кратко ответь на вопрос по Risk of Rain 2."
        user_prompt = question

    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0,
        max_tokens=300,
        reasoning_effort="none"
    )

    content = response.choices[0].message.content

    if not content:
        print("Модель вернула пустой ответ.")
        print("Finish reason:", response.choices[0].finish_reason)
        print("Полный ответ API:", response)

        return "Модель не вернула текстовый ответ."

    return content.strip()



def main():
    # Загружаем индекс
    with open("index.json", "r", encoding="utf-8") as f:
        index = json.load(f)

    question = input("Введите вопрос: ").strip()

    if not question:
        print("Вопрос не может быть пустым.")
        return

    # Получаем embedding вопроса
    question_embedding = get_embedding(question)

    # Ищем три наиболее похожих фрагмента
    top_chunks = find_top_chunks(
        question_embedding,
        index,
        top_k=4
    )

    # Формируем контекст для RAG
    context_parts = []

    print("\n=== Найденные фрагменты ===")

    for i, item in enumerate(top_chunks, start=1):
        record = item["record"]
        similarity = item["similarity"]

        chunk_id = record.get("id", f"Фрагмент {i}")

        print(f"\n{i}. {chunk_id}")
        print(f"Cosine similarity: {similarity:.4f}")
        print(record["text"])

        context_parts.append(
            f"[{chunk_id}]\n{record['text']}"
        )

    context = "\n\n".join(context_parts)

    print("\n=== Генерация ответа с RAG ===", flush=True)

    try:
        rag_answer = ask_llm(question, context)
        print("\n=== ОТВЕТ С RAG ===")
        print(rag_answer, flush=True)
    except Exception as e:
        print(f"Ошибка при генерации RAG: {e}")
        rag_answer = None

    print("\n=== Генерация ответа без RAG ===", flush=True)

    try:
        normal_answer = ask_llm(question)
        print("\n=== ОТВЕТ БЕЗ RAG ===")
        print(normal_answer, flush=True)
    except Exception as e:
        print(f"Ошибка при генерации ответа без RAG: {e}")
        normal_answer = None





if __name__ == "__main__":
    main()
