import argparse
import json
from pathlib import Path

from . import (
\tadd_documents_to_vectorstore,
\tbuild_chat_llm,
\tbuild_embeddings,
\tcreate_rag_chain,
\tget_chroma_vectorstore,
\tget_settings,
\tingest_from_sources,
)


def cmd_ingest(args: argparse.Namespace) -> None:
\tsettings = get_settings()
\tembeddings = build_embeddings(settings)
\tPath(settings.chroma_dir).mkdir(parents=True, exist_ok=True)
\tvectorstore = get_chroma_vectorstore(settings.chroma_dir, embeddings)

\tdocuments = ingest_from_sources(args.sources)
\tcount = add_documents_to_vectorstore(vectorstore, documents)
\tprint(json.dumps({"ok": True, "vector_count": count}, ensure_ascii=False))


def cmd_ask(args: argparse.Namespace) -> None:
\tsettings = get_settings()
\tembeddings = build_embeddings(settings)
\tvectorstore = get_chroma_vectorstore(settings.chroma_dir, embeddings)
\tretriever = vectorstore.as_retriever(search_kwargs={"k": args.k})
\tllm = build_chat_llm(settings)
\tchain = create_rag_chain(llm, retriever)

\tresult = chain.invoke({"query": args.query})
\tprint(json.dumps(result, ensure_ascii=False, default=str))


def main() -> None:
\tparser = argparse.ArgumentParser(prog="rag")
\tsub = parser.add_subparsers(dest="cmd", required=True)

\tp_ingest = sub.add_parser("ingest", help="Ingest sources.yaml into vector store")
\tp_ingest.add_argument("--sources", type=str, required=True, help="Path to sources.yaml")
\tp_ingest.set_defaults(func=cmd_ingest)

\tp_ask = sub.add_parser("ask", help="Ask a question against the knowledge base")
\tp_ask.add_argument("--query", type=str, required=True)
\tp_ask.add_argument("-k", type=int, default=4, help="top-k retrieval")
\tp_ask.set_defaults(func=cmd_ask)

\targs = parser.parse_args()
\targs.func(args)


if __name__ == "__main__":
\tmain()
