import asyncio
import os
from datetime import datetime
from pathlib import Path

import numpy as np
from dotenv import load_dotenv

from lightrag import LightRAG, QueryParam
from lightrag.kg.json_doc_status_impl import JsonDocStatusStorage
from lightrag.llm.openai import openai_complete_if_cache, openai_embed
from lightrag.utils import EmbeddingFunc


load_dotenv()

WORKING_DIR = "./rag_storage_aquaculture"
KNOWLEDGE_FILE = Path("aquaculture_knowledge.txt")
RESULTS_DIR = Path("results")
RESULT_FILE = RESULTS_DIR / "aquaculture_demo_result.md"
DEMO_QUESTION = "溶解氧偏低时为什么不宜正常投喂？"


async def llm_model_func(prompt, system_prompt=None, history_messages=None, **kwargs):
    if history_messages is None:
        history_messages = []
    return await openai_complete_if_cache(
        os.getenv("LLM_MODEL"),
        prompt,
        system_prompt=system_prompt,
        history_messages=history_messages,
        api_key=os.getenv("SILICONFLOW_API_KEY"),
        base_url=os.getenv("SILICONFLOW_BASE_URL"),
        **kwargs,
    )


async def embedding_func(texts: list[str]) -> np.ndarray:
    return await openai_embed(
        texts,
        model=os.getenv("EMBEDDING_MODEL"),
        api_key=os.getenv("SILICONFLOW_API_KEY"),
        base_url=os.getenv("SILICONFLOW_BASE_URL"),
    )


def require_env() -> None:
    missing = [
        key
        for key in [
            "SILICONFLOW_API_KEY",
            "SILICONFLOW_BASE_URL",
            "LLM_MODEL",
            "EMBEDDING_MODEL",
        ]
        if not os.getenv(key)
    ]
    if missing:
        raise RuntimeError(f"Missing required environment variables: {', '.join(missing)}")


async def build_rag() -> LightRAG:
    os.makedirs(WORKING_DIR, exist_ok=True)

    rag = LightRAG(
        working_dir=WORKING_DIR,
        llm_model_func=llm_model_func,
        embedding_func=EmbeddingFunc(
            embedding_dim=1024,
            max_token_size=8192,
            func=embedding_func,
        ),
    )

    rag.doc_status = JsonDocStatusStorage(
        global_config={"working_dir": WORKING_DIR},
        embedding_func=embedding_func,
        namespace="default",
    )
    await rag.doc_status.initialize()
    return rag


def save_result(question: str, answer: str) -> None:
    RESULTS_DIR.mkdir(exist_ok=True)
    content = f"""# Aquaculture Naive RAG Demo Result

- Time: {datetime.now().isoformat(timespec="seconds")}
- Knowledge file: {KNOWLEDGE_FILE}
- Working dir: {WORKING_DIR}
- Query mode: naive

## Question

{question}

## Answer

{answer}
"""
    RESULT_FILE.write_text(content, encoding="utf-8")


async def main():
    require_env()
    if not KNOWLEDGE_FILE.exists():
        raise FileNotFoundError(f"Knowledge file not found: {KNOWLEDGE_FILE}")

    knowledge_text = KNOWLEDGE_FILE.read_text(encoding="utf-8").strip()
    if not knowledge_text:
        raise ValueError(f"Knowledge file is empty: {KNOWLEDGE_FILE}")

    rag = await build_rag()
    await rag.ainsert(knowledge_text)

    result = await rag.aquery(DEMO_QUESTION, param=QueryParam(mode="naive"))
    save_result(DEMO_QUESTION, result)

    print("\n===== 水产养殖 naive RAG 回答 =====\n")
    print(result)
    print(f"\nResult saved to: {RESULT_FILE}")


if __name__ == "__main__":
    asyncio.run(main())
