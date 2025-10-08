from typing import Any

from langchain_openai import ChatOpenAI, OpenAIEmbeddings

from .config import Settings


def build_chat_llm(settings: Settings) -> ChatOpenAI:
\treturn ChatOpenAI(
\t\tapi_key=settings.openai_api_key,
\t\tbase_url=settings.openai_base_url,
\t\tmodel=settings.openai_chat_model,
\t\ttemperature=0,
\t)


def build_embeddings(settings: Settings) -> OpenAIEmbeddings:
\treturn OpenAIEmbeddings(
\t\tapi_key=settings.openai_api_key,
\t\tbase_url=settings.openai_base_url,
\t\tmodel=settings.openai_embed_model,
\t)
