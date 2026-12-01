"""
Test PDF processing and text chunking
"""
from ml.pdf_processor import extract_text_from_pdf, extract_text_with_metadata, get_pdf_info
from ml.text_chunker import create_chunks, create_smart_chunks, create_chunks_by_paragraphs, get_chunk_statistics
import os

# Change this to the path of your actual PDF
pdf_path = "sample.pdf"

def main():
    print("🧪 Testing PDF Processing and Text Chunking\n")
    
    # Check if PDF exists, create if not
    if not os.path.exists(pdf_path):
        print(f"📄 Sample PDF not found. Creating one...\n")
        from create_sample_pdf import create_sample_pdf
        create_sample_pdf(pdf_path)
        print()
    
    # Get PDF info
    print("📊 PDF Information:")
    info = get_pdf_info(pdf_path)
    for key, value in info.items():
        print(f"  {key}: {value}")
    print()
    
    # Extract text
    print("⚙️  Extracting text from PDF...")
    pages = extract_text_from_pdf(pdf_path)
    print(f"✅ Number of pages: {len(pages)}\n")
    
    # Show first page preview
    if pages:
        print("📄 First Page Preview:")
        preview = pages[0]["text"][:200].replace('\n', ' ')
        print(f"  {preview}...\n")
    
    # Test basic chunking
    print("📦 Creating basic chunks (1000 chars, 150 overlap)...")
    chunks = create_chunks(pages, chunk_size=1000, overlap=150)
    print(f"✅ Number of chunks: {len(chunks)}\n")
    
    # Show chunk statistics
    stats = get_chunk_statistics(chunks)
    print("📈 Chunk Statistics:")
    for key, value in stats.items():
        if isinstance(value, float):
            print(f"  {key}: {value:.2f}")
        else:
            print(f"  {key}: {value}")
    print()
    
    # Display the first chunk
    if chunks:
        print("📝 First Chunk:")
        print(f"  Chunk ID: {chunks[0]['chunk_id']}")
        print(f"  Page: {chunks[0]['page']}")
        print(f"  Text length: {len(chunks[0]['text'])} characters")
        print(f"  Text preview:")
        preview_text = chunks[0]["text"][:300].replace('\n', ' ')
        print(f"  \"{preview_text}...\"\n")
    
    # Test smart chunking
    print("🧠 Creating smart chunks (sentence-aware)...")
    smart_chunks = create_smart_chunks(pages, chunk_size=1000, overlap=150)
    print(f"✅ Number of smart chunks: {len(smart_chunks)}")
    
    smart_stats = get_chunk_statistics(smart_chunks)
    print(f"  Average chunk size: {smart_stats['avg_chunk_size']:.2f} characters\n")
    
    # Test paragraph-based chunking
    print("📑 Creating paragraph-based chunks...")
    para_chunks = create_chunks_by_paragraphs(pages, max_chunk_size=2000)
    print(f"✅ Number of paragraph chunks: {len(para_chunks)}")
    
    if para_chunks:
        avg_para_count = sum(c.get('paragraph_count', 0) for c in para_chunks) / len(para_chunks)
        print(f"  Average paragraphs per chunk: {avg_para_count:.1f}\n")
    
    # Test metadata extraction
    print("🔍 Extracting metadata...")
    data_with_metadata = extract_text_with_metadata(pdf_path)
    metadata = data_with_metadata["metadata"]
    print("📋 Document Metadata:")
    for key, value in metadata.items():
        if value:  # Only show non-empty metadata
            print(f"  {key}: {value}")
    
    print("\n✨ All tests completed successfully!")
    
    # Summary
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    print(f"PDF File: {pdf_path}")
    print(f"Total Pages: {len(pages)}")
    print(f"Basic Chunks: {len(chunks)}")
    print(f"Smart Chunks: {len(smart_chunks)}")
    print(f"Paragraph Chunks: {len(para_chunks)}")
    print(f"Total Characters: {stats['total_characters']:,}")
    print(f"Total Words: {stats['total_words']:,}")
    print("="*60)

if __name__ == "__main__":
    main()
