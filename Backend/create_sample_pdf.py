"""
Create a sample PDF for testing
"""
import pymupdf

def create_sample_pdf(output_path="sample.pdf"):
    """Create a simple multi-page PDF with sample text."""
    
    # Create a new PDF
    doc = pymupdf.open()
    
    # Page 1: Introduction
    page1 = doc.new_page()
    page1_text = """
    Document Intelligence and Research
    
    Introduction
    
    This is a sample PDF document created for testing DocuMind's text extraction 
    and chunking capabilities. The document contains multiple pages with different 
    types of content to demonstrate how the system processes various text structures.
    
    DocuMind is an AI-powered document research assistant that helps users analyze, 
    search, and extract insights from their documents. It uses advanced natural 
    language processing and machine learning techniques to understand document content.
    
    Key Features:
    - Semantic search across documents
    - Intelligent text chunking
    - Citation tracking with page numbers
    - AI-powered question answering
    """
    
    page1.insert_text((50, 50), page1_text, fontsize=11)
    
    # Page 2: Technical Details
    page2 = doc.new_page()
    page2_text = """
    Technical Architecture
    
    The system is built on several key components:
    
    1. PDF Processing
    The PDF processor extracts text from documents while preserving page structure
    and metadata. It uses PyMuPDF (fitz) for reliable text extraction across various
    PDF formats and encodings.
    
    2. Text Chunking
    Documents are split into overlapping chunks to maintain context. The chunking
    algorithm ensures that related content stays together, making it easier for the
    AI to understand the document's meaning.
    
    3. Embeddings Generation
    Each text chunk is converted into a numerical vector (embedding) using the
    sentence-transformers library. This allows for semantic similarity comparisons.
    
    4. Semantic Search
    When a user asks a question, the system generates an embedding for the query
    and finds the most relevant document chunks by comparing vector similarities.
    """
    
    page2.insert_text((50, 50), page2_text, fontsize=11)
    
    # Page 3: Use Cases
    page3 = doc.new_page()
    page3_text = """
    Use Cases and Applications
    
    Research and Academia
    Students and researchers can upload academic papers, extract key information,
    and quickly find relevant passages when writing literature reviews or preparing
    presentations.
    
    Legal Document Analysis
    Law firms can process contracts, case files, and legal briefs to find specific
    clauses, precedents, or relevant information across large document collections.
    
    Business Intelligence
    Companies can analyze reports, whitepapers, and market research documents to
    extract insights, identify trends, and support data-driven decision making.
    
    Medical Records Management
    Healthcare providers can search patient records, research papers, and clinical
    guidelines to support diagnosis and treatment decisions.
    
    Conclusion
    DocuMind represents a new approach to document management that goes beyond
    simple keyword search to understand the semantic meaning of your documents.
    """
    
    page3.insert_text((50, 50), page3_text, fontsize=11)
    
    # Set metadata
    doc.set_metadata({
        "title": "DocuMind Sample Document",
        "author": "DocuMind AI",
        "subject": "Document Processing and AI",
        "creator": "DocuMind Test Suite"
    })
    
    # Save the PDF
    doc.save(output_path)
    doc.close()
    
    print(f"✅ Sample PDF created: {output_path}")
    return output_path

if __name__ == "__main__":
    create_sample_pdf()
