"""Load PDF and docs RAG chunks into LangChain Documents via live Apify Actors.

pip install apify-client langchain-core
export APIFY_TOKEN="apify_api_..."
python examples/langchain_pdf_rag.py
"""

import os
from apify_client import ApifyClient
from langchain_core.documents import Document


def fetch_chunks(client: ApifyClient, actor_id: str, run_input: dict) -> list[Document]:
    run = client.actor(actor_id).call(run_input=run_input)
    docs: list[Document] = []
    for item in client.dataset(run["defaultDatasetId"]).iterate_items():
        source = item.get("url") or ""
        chunks = item.get("chunks") or [{"text": item.get("markdown") or "", "index": 0}]
        for idx, chunk in enumerate(chunks):
            text = chunk.get("text") or chunk.get("content") or ""
            if text.strip():
                docs.append(
                    Document(
                        page_content=text,
                        metadata={
                            "source": source,
                            "title": item.get("title") or "",
                            "actor": actor_id,
                            "chunk_index": chunk.get("index", idx),
                        },
                    )
                )
    return docs


def main() -> None:
    token = os.environ["APIFY_TOKEN"]
    client = ApifyClient(token)

    pdf_docs = fetch_chunks(
        client,
        "vimplement/document-to-markdown",
        {
            "urls": ["https://arxiv.org/pdf/1706.03762"],
            "outputFormat": "markdown",
            "ocr": "auto",
            "extractTables": True,
            "chunkSize": 500,
        },
    )
    site_docs = fetch_chunks(
        client,
        "vimplement/website-to-llm-markdown-rag-crawler",
        {
            "startUrls": ["https://modelcontextprotocol.io/introduction"],
            "crawlMode": "auto",
            "maxPages": 10,
            "includeFrontmatter": True,
            "chunkMaxTokens": 500,
        },
    )

    all_docs = pdf_docs + site_docs
    print(f"Loaded {len(all_docs)} RAG chunks ({len(pdf_docs)} PDF, {len(site_docs)} docs)")
    for doc in all_docs[:3]:
        print(f"- [{doc.metadata['actor']}] {doc.metadata['source']} ({len(doc.page_content)} chars)")


if __name__ == "__main__":
    main()
