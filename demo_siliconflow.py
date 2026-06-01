import os
import asyncio
import numpy as np
from dotenv import load_dotenv

from lightrag import LightRAG, QueryParam
from lightrag.llm.openai import openai_complete_if_cache, openai_embed
from lightrag.utils import EmbeddingFunc
from lightrag.kg.json_doc_status_impl import JsonDocStatusStorage

load_dotenv()

WORKING_DIR = "./rag_storage"

async def llm_model_func(prompt, system_prompt=None, history_messages=[], **kwargs):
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

async def main():
    # 确保存储目录存在
    os.makedirs(WORKING_DIR, exist_ok=True)

    # 创建 LightRAG 实例
    rag = LightRAG(
        working_dir=WORKING_DIR,
        llm_model_func=llm_model_func,
        embedding_func=EmbeddingFunc(
            embedding_dim=1024,
            max_token_size=8192,
            func=embedding_func,
        ),
    )

    # 正确初始化 JsonDocStatusStorage
    rag.doc_status = JsonDocStatusStorage(
        global_config={"working_dir": WORKING_DIR},
        embedding_func=embedding_func,
        namespace="default"
    )
    await rag.doc_status.initialize()

    # 插入测试内容
    await rag.ainsert("""
LightRAG 是一种轻量级 RAG 框架。
它结合了向量检索、图结构关系和实体关系抽取。
它支持 naive、local、global、hybrid 等查询模式。
""")

    # 查询示例
    result = await rag.aquery(
        "LightRAG 的核心思想是什么？",
        param=QueryParam(mode="naive")
    )

    print("\n===== 模型回答 =====\n")
    print(result)

if __name__ == "__main__":
    asyncio.run(main())