from functools import lru_cache
from typing import Optional

from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict


load_dotenv()  # Load variables from a local .env if present


class Settings(BaseSettings):
\topenai_api_key: str
\topenai_base_url: str

\t# Optional model names can be overridden in .env
\topenai_chat_model: str = "gpt-4o-mini"
\topenai_embed_model: str = "text-embedding-3-large"

\t# Vector store persistence
\tchroma_dir: str = "./storage/chroma"

\tmodel_config = SettingsConfigDict(env_file=".env", extra="ignore")


@lru_cache(maxsize=1)
def get_settings() -> Settings:
\treturn Settings()
