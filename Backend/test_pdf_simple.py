"""
Simple test for PDF processing and text chunking (without embeddings)
"""
from ml.pdf_processor import extract_text_from_pdf, get_pdf_info
from ml.text_chunker import create_chunks, get_chunk_statistics
import os

# Change this to the path of your actual PDF
pdf_path = "sample.pdf"

print("🧪 Testing PDF Processing and Text Chunking\n")

# Check if PDF exists
if not os.path.exists(pdf_path):
    print(f"❌ Error: {pdf_path} not found!")
    print("   Run 'python create_sample_pdf.py' first to create a sample PDF.\n")
    exit(1)

# Get PDF info
print("📊 PDF Information:")
info = get_pdf_info(pdf_path)
for key, value in info.items():
    print(f"  {key}: {value}")
print()

# Extract text
print("⚙️  Extracting text from PDF...")
pages = extract_text_from_pdf(pdf_path)
print(f"✅ Extracted {len(pages)} pages\n")

# Show first page content
if pages:
    print(f"📄 Page 1 Content (first 200 chars):")
    preview = pages[0]["text"][:200].strip()
    print(f"  {preview}...\n")

# Split text into chunks
print("📦 Creating text chunks (chunk_size=1000, overlap=150)...")
chunks = create_chunks(pages, chunk_size=1000, overlap=150)
print(f"✅ Created {len(chunks)} chunks\n")

# Get statistics
stats = get_chunk_statistics(chunks)
print("📈 Chunk Statistics:")
print(f"  Total chunks: {stats['total_chunks']}")
print(f"  Total characters: {stats['total_characters']:,}")
print(f"  Total words: {stats['total_words']:,}")
print(f"  Average chunk size: {stats['avg_chunk_size']:.0f} characters")
print(f"  Min chunk size: {stats['min_chunk_size']} characters")
print(f"  Max chunk size: {stats['max_chunk_size']} characters")
print()

# Display the first chunk
if chunks:
    print("📝 First Chunk Details:")
    first_chunk = chunks[0]
    print(f"  Chunk ID: {first_chunk['chunk_id']}")
    print(f"  Page number: {first_chunk['page']}")
    print(f"  Text length: {len(first_chunk['text'])} characters")
    print(f"  Start char: {first_chunk['start_char']}")
    print(f"  End char: {first_chunk['end_char']}")
    print(f"\n  Text content:")
    print(f"  {first_chunk['text'][:300]}...")
    print()

# Show chunk distribution by page
print("📊 Chunks per page:")
page_chunks = {}
for chunk in chunks:
    page = chunk['page']
    page_chunks[page] = page_chunks.get(page, 0) + 1

for page, count in sorted(page_chunks.items()):
    print(f"  Page {page}: {count} chunks")

print("\n✨ Test completed successfully!")
