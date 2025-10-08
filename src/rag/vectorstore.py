from typing import Iterable, Optional

from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings


def get_chroma_vectorstore(
\tpersist_directory: str,
\tembeddings: OpenAIEmbeddings,
) -> Chroma:
\treturn Chroma(
\t\tpersist_directory=persist_directory,
\t\tembedding_function=embeddings,
\t)


def add_documents_to_vectorstore(
\tvectorstore: Chroma,
\tdocuments: Iterable[Document],
) -> int:
\tvectorstore.add_documents(list(documents))
\tvectorstore.persist()
\treturn vectorstore._collection.count()  # type: ignore[attr-defined]
