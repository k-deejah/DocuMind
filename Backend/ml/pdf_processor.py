"""
PDF text extraction module for DocuMind
"""
import pymupdf  # PyMuPDF


def extract_text_from_pdf(pdf_path):
    """
    Extract text from a PDF file, maintaining page structure.
    
    Args:
        pdf_path: Path to the PDF file
        
    Returns:
        list: List of dictionaries with 'page' and 'text' keys
    """
    pages = []
    
    try:
        # Open the PDF
        doc = pymupdf.open(pdf_path)
        
        # Extract text from each page
        for page_num in range(len(doc)):
            page = doc[page_num]
            text = page.get_text()
            
            pages.append({
                "page": page_num + 1,  # 1-indexed page numbers
                "text": text
            })
        
        doc.close()
        
    except Exception as e:
        print(f"Error extracting text from PDF: {e}")
        raise
    
    return pages


def extract_text_with_metadata(pdf_path):
    """
    Extract text with additional metadata (title, author, etc.)
    
    Args:
        pdf_path: Path to the PDF file
        
    Returns:
        dict: Contains 'pages' list and 'metadata' dict
    """
    try:
        doc = pymupdf.open(pdf_path)
        
        # Get document metadata
        metadata = {
            "title": doc.metadata.get("title", ""),
            "author": doc.metadata.get("author", ""),
            "subject": doc.metadata.get("subject", ""),
            "creator": doc.metadata.get("creator", ""),
            "producer": doc.metadata.get("producer", ""),
            "creation_date": doc.metadata.get("creationDate", ""),
            "mod_date": doc.metadata.get("modDate", ""),
            "num_pages": len(doc)
        }
        
        # Extract text from pages
        pages = []
        for page_num in range(len(doc)):
            page = doc[page_num]
            text = page.get_text()
            
            pages.append({
                "page": page_num + 1,
                "text": text
            })
        
        doc.close()
        
        return {
            "pages": pages,
            "metadata": metadata
        }
        
    except Exception as e:
        print(f"Error extracting PDF with metadata: {e}")
        raise


def get_pdf_info(pdf_path):
    """
    Get basic information about a PDF without extracting all text.
    
    Args:
        pdf_path: Path to the PDF file
        
    Returns:
        dict: Basic PDF information
    """
    try:
        doc = pymupdf.open(pdf_path)
        
        info = {
            "num_pages": len(doc),
            "title": doc.metadata.get("title", "Untitled"),
            "author": doc.metadata.get("author", "Unknown"),
            "file_size_bytes": doc.xref_length(),
        }
        
        doc.close()
        return info
        
    except Exception as e:
        print(f"Error getting PDF info: {e}")
        raise
