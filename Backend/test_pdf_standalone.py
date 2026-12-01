"""
Standalone PDF processing test (no ml module imports)
"""
import pymupdf
import os

pdf_path = "sample.pdf"

print("🧪 Testing PDF Processing\n")

if not os.path.exists(pdf_path):
    print(f"❌ Error: {pdf_path} not found!")
    exit(1)

# Open and extract
print("📄 Opening PDF...")
doc = pymupdf.open(pdf_path)
print(f"✅ PDF loaded: {len(doc)} pages\n")

# Extract text from each page
pages = []
for page_num in range(len(doc)):
    page = doc[page_num]
    text = page.get_text()
    pages.append({
        "page": page_num + 1,
        "text": text
    })
    print(f"  Page {page_num + 1}: {len(text)} characters")

doc.close()

# Create chunks
print(f"\n📦 Creating chunks...")
chunks = []
chunk_id = 0
chunk_size = 1000
overlap = 150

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
                "text": chunk_text
            })
            chunk_id += 1
        
        if end >= len(text):
            break
        
        start = end - overlap

print(f"✅ Created {len(chunks)} chunks\n")

# Display first chunk
if chunks:
    print("📝 First Chunk:")
    print(f"  ID: {chunks[0]['chunk_id']}")
    print(f"  Page: {chunks[0]['page']}")
    print(f"  Length: {len(chunks[0]['text'])} chars\n")
    print(f"  Text preview:")
    print(f"  {chunks[0]['text'][:250]}...\n")

print("✨ Test completed!")
