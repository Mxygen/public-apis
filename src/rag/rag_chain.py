from typing import Optional

from langchain.chains import RetrievalQA
from langchain_core.language_models import BaseLanguageModel
from langchain_core.vectorstores import VectorStoreRetriever
from langchain_core.prompts import PromptTemplate


DEFAULT_PROMPT = PromptTemplate.from_template(
\t"""
你是一个严谨的助理，需仅依据提供的上下文回答问题。
若上下文不足以回答，请直接回答“未在知识库中找到足够信息”。

问题：{question}

上下文：
{context}

请使用简洁、分点格式作答。
"""
)


def create_rag_chain(llm: BaseLanguageModel, retriever: VectorStoreRetriever) -> RetrievalQA:
\treturn RetrievalQA.from_chain_type(
\t\tllm=llm,
\t\tchain_type="stuff",
\t\tretriever=retriever,
\t\tchain_type_kwargs={"prompt": DEFAULT_PROMPT},
\t\treturn_source_documents=True,
\t)


def ask(chain: RetrievalQA, query: str) -> dict:
\treturn chain.invoke({"query": query})
