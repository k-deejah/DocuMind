# ML module for DocuMind
from .embeddings import generate_embeddings, compute_similarity, find_similar_documents
from .pdf_processor import extract_text_from_pdf, extract_text_with_metadata, get_pdf_info
from .text_chunker import create_chunks, create_smart_chunks, create_chunks_by_paragraphs, get_chunk_statistics
from .vector_store import DocumentSearch, HybridSearch

__all__ = [
    # Embeddings
    'generate_embeddings',
    'compute_similarity',
    'find_similar_documents',
    # PDF Processing
    'extract_text_from_pdf',
    'extract_text_with_metadata',
    'get_pdf_info',
    # Text Chunking
    'create_chunks',
    'create_smart_chunks',
    'create_chunks_by_paragraphs',
    'get_chunk_statistics',
    # Vector Store
    'DocumentSearch',
    'HybridSearch'
]
