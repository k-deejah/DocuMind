"""
Text chunking module for splitting documents into manageable pieces
"""


def create_chunks(pages, chunk_size=1000, overlap=150):
    """
    Split extracted PDF text into smaller overlapping chunks.
    Keep the original page number for citations.
    
    Args:
        pages: List of dictionaries with 'page' and 'text' keys
        chunk_size: Maximum characters per chunk (default: 1000)
        overlap: Characters to overlap between chunks (default: 150)
        
    Returns:
        list: List of dictionaries with 'page', 'text', and 'chunk_id' keys
    """
    chunks = []
    chunk_id = 0
    
    for page_data in pages:
        text = page_data["text"]
        page_number = page_data["page"]
        start = 0
        
        while start < len(text):
            end = start + chunk_size
            chunk_text = text[start:end].strip()
            
            if chunk_text:
                chunks.append({
                    "chunk_id": chunk_id,
                    "page": page_number,
                    "text": chunk_text,
                    "start_char": start,
                    "end_char": min(end, len(text))
                })
                chunk_id += 1
            
            if end >= len(text):
                break
            
            start = end - overlap
    
    return chunks


def create_smart_chunks(pages, chunk_size=1000, overlap=150):
    """
    Create chunks with smarter boundaries (avoid splitting mid-sentence).
    
    Args:
        pages: List of dictionaries with 'page' and 'text' keys
        chunk_size: Target characters per chunk
        overlap: Characters to overlap between chunks
        
    Returns:
        list: List of chunk dictionaries
    """
    chunks = []
    chunk_id = 0
    
    for page_data in pages:
        text = page_data["text"]
        page_number = page_data["page"]
        start = 0
        
        while start < len(text):
            end = start + chunk_size
            
            # Try to find a sentence boundary near the end
            if end < len(text):
                # Look for sentence endings (.!?) in the last 100 characters
                search_start = max(end - 100, start)
                chunk_text = text[start:end]
                
                # Find the last sentence ending
                for delimiter in ['. ', '! ', '? ', '.\n', '!\n', '?\n']:
                    last_pos = chunk_text.rfind(delimiter, search_start - start)
                    if last_pos > 0:
                        end = start + last_pos + len(delimiter)
                        break
            
            chunk_text = text[start:end].strip()
            
            if chunk_text:
                chunks.append({
                    "chunk_id": chunk_id,
                    "page": page_number,
                    "text": chunk_text,
                    "start_char": start,
                    "end_char": min(end, len(text)),
                    "word_count": len(chunk_text.split())
                })
                chunk_id += 1
            
            if end >= len(text):
                break
            
            start = end - overlap
    
    return chunks


def create_chunks_by_paragraphs(pages, max_chunk_size=2000):
    """
    Create chunks by grouping complete paragraphs.
    
    Args:
        pages: List of dictionaries with 'page' and 'text' keys
        max_chunk_size: Maximum characters per chunk
        
    Returns:
        list: List of chunk dictionaries
    """
    chunks = []
    chunk_id = 0
    
    for page_data in pages:
        text = page_data["text"]
        page_number = page_data["page"]
        
        # Split by double newlines (paragraph breaks)
        paragraphs = text.split('\n\n')
        
        current_chunk = []
        current_size = 0
        
        for para in paragraphs:
            para = para.strip()
            if not para:
                continue
            
            para_size = len(para)
            
            # If adding this paragraph exceeds max size, save current chunk
            if current_size + para_size > max_chunk_size and current_chunk:
                chunk_text = '\n\n'.join(current_chunk)
                chunks.append({
                    "chunk_id": chunk_id,
                    "page": page_number,
                    "text": chunk_text,
                    "word_count": len(chunk_text.split()),
                    "paragraph_count": len(current_chunk)
                })
                chunk_id += 1
                current_chunk = []
                current_size = 0
            
            current_chunk.append(para)
            current_size += para_size
        
        # Add remaining paragraphs
        if current_chunk:
            chunk_text = '\n\n'.join(current_chunk)
            chunks.append({
                "chunk_id": chunk_id,
                "page": page_number,
                "text": chunk_text,
                "word_count": len(chunk_text.split()),
                "paragraph_count": len(current_chunk)
            })
            chunk_id += 1
    
    return chunks


def get_chunk_statistics(chunks):
    """
    Calculate statistics about chunks.
    
    Args:
        chunks: List of chunk dictionaries
        
    Returns:
        dict: Statistics about the chunks
    """
    if not chunks:
        return {}
    
    chunk_sizes = [len(chunk['text']) for chunk in chunks]
    
    return {
        "total_chunks": len(chunks),
        "total_characters": sum(chunk_sizes),
        "avg_chunk_size": sum(chunk_sizes) / len(chunks),
        "min_chunk_size": min(chunk_sizes),
        "max_chunk_size": max(chunk_sizes),
        "total_words": sum(len(chunk['text'].split()) for chunk in chunks)
    }
