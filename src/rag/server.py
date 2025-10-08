from fastapi import FastAPI, Query

from . import build_chat_llm, build_embeddings, create_rag_chain, get_chroma_vectorstore, get_settings


app = FastAPI(title="RAG KB (Ark-compatible)")


@app.on_event("startup")
def _startup() -> None:
\tsettings = get_settings()
\tapp.state.embeddings = build_embeddings(settings)
\tapp.state.vectorstore = get_chroma_vectorstore(settings.chroma_dir, app.state.embeddings)
\tapp.state.retriever = app.state.vectorstore.as_retriever(search_kwargs={"k": 4})
\tapp.state.llm = build_chat_llm(settings)
\tapp.state.chain = create_rag_chain(app.state.llm, app.state.retriever)


@app.get("/healthz")
def healthz() -> dict:
\treturn {"ok": True}


@app.get("/ask")
def ask(q: str = Query(..., description="问题"), k: int = Query(4, ge=1, le=20)) -> dict:
\t# adjust retriever k dynamically
\tapp.state.retriever.search_kwargs = {"k": k}
\tresult = app.state.chain.invoke({"query": q})
\treturn result
