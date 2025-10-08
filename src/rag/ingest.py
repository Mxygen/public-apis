from typing import Iterable, List, Tuple

import yaml
from bs4 import BeautifulSoup
from langchain_community.document_loaders import WebBaseLoader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_sources_yaml(path: str) -> List[str]:
\twith open(path, "r", encoding="utf-8") as f:
\t\tdata = yaml.safe_load(f)
\tweb = data.get("web", [])
\turls = [entry["url"] for entry in web if isinstance(entry, dict) and entry.get("url")]
\treturn urls


def fetch_web_documents(urls: List[str]) -> List[Document]:
\tloader = WebBaseLoader(urls)
\tdocuments = loader.load()
\tcleaned: List[Document] = []
\tfor doc in documents:
\t\t# Basic cleanup: strip excessive whitespace
\t\tcontent = "\n".join([line.strip() for line in doc.page_content.splitlines() if line.strip()])
\t\tcleaned.append(Document(page_content=content, metadata=doc.metadata))
\treturn cleaned


def split_documents(
\tdocuments: List[Document],
\tchunk_size: int = 1000,
\tchunk_overlap: int = 150,
) -> List[Document]:
\tsplitter = RecursiveCharacterTextSplitter(
\t\tchunk_size=chunk_size,
\t\tchunk_overlap=chunk_overlap,
\t\tadd_start_index=True,
\t)
\treturn splitter.split_documents(documents)


def ingest_from_sources(sources_yaml: str) -> List[Document]:
\turls = load_sources_yaml(sources_yaml)
\tdocs = fetch_web_documents(urls)
\treturn split_documents(docs)
