from retrieval.pdf_loader import load_pdf
from retrieval.chunker import chunk_text
from retrieval.embeddings import create_embeddings
from retrieval.vector_store import VectorStore
from retrieval.retriever import retrieve


def get_pdf_context(pdf_path, query):
    """
    Runs the complete RAG pipeline.
    """

    # Load PDF
    text = load_pdf(pdf_path)

    # Split into chunks
    chunks = chunk_text(text)

    # Create embeddings
    embeddings = create_embeddings(chunks)

    # Create vector store
    store = VectorStore()

    store.add(
        embeddings,
        chunks
    )

    # Retrieve relevant chunks
    results = retrieve(
        query,
        store
    )

    return "\n\n".join(results)