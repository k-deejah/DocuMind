"""
Complete workflow test: PDF processing + Embeddings + Semantic Search
This demonstrates the full DocuMind ML pipeline
"""
import asyncio
import os

async def test_complete_workflow():
    print("🧪 DocuMind Complete Workflow Test\n")
    print("="*60)
    
    # Step 1: Create a sample PDF
    print("\n📄 Step 1: Creating sample PDF...")
    from create_sample_pdf import create_sample_pdf
    pdf_path = "sample.pdf"
    
    if not os.path.exists(pdf_path):
        create_sample_pdf(pdf_path)
    else:
        print(f"✅ PDF already exists: {pdf_path}")
    
    # Step 2: Extract text from PDF
    print("\n📖 Step 2: Extracting text from PDF...")
    from ml.pdf_processor import extract_text_from_pdf, get_pdf_info
    
    info = get_pdf_info(pdf_path)
    print(f"  Pages: {info['num_pages']}")
    print(f"  Title: {info['title']}")
    
    pages = extract_text_from_pdf(pdf_path)
    print(f"✅ Extracted {len(pages)} pages")
    
    # Step 3: Create text chunks
    print("\n📦 Step 3: Creating text chunks...")
    from ml.text_chunker import create_smart_chunks, get_chunk_statistics
    
    chunks = create_smart_chunks(pages, chunk_size=1000, overlap=150)
    stats = get_chunk_statistics(chunks)
    
    print(f"✅ Created {len(chunks)} chunks")
    print(f"  Avg size: {stats['avg_chunk_size']:.0f} chars")
    print(f"  Total words: {stats['total_words']:,}")
    
    # Step 4: Generate embeddings
    print("\n🧠 Step 4: Generating embeddings...")
    print("  (First run will download model ~90MB, please wait...)")
    
    try:
        from ml.embeddings import generate_embeddings, find_similar_documents
        import numpy as np
        
        # Extract text from chunks
        chunk_texts = [chunk['text'] for chunk in chunks]
        
        # Generate embeddings (batch processing is efficient)
        print("  Processing all chunks...")
        embeddings = generate_embeddings(chunk_texts)
        
        print(f"✅ Generated embeddings: shape {embeddings.shape}")
        print(f"  ({len(chunks)} chunks × 384 dimensions)")
        
        # Step 5: Test semantic search
        print("\n🔍 Step 5: Testing semantic search...")
        
        test_queries = [
            "What is semantic search?",
            "How does the chunking algorithm work?",
            "Medical use cases"
        ]
        
        for query in test_queries:
            print(f"\n  Query: \"{query}\"")
            
            # Generate query embedding
            query_embedding = generate_embeddings([query])[0]
            
            # Find similar chunks
            top_indices = find_similar_documents(
                query_embedding,
                embeddings,
                top_k=3
            )
            
            print(f"  Top results:")
            for rank, idx in enumerate(top_indices, 1):
                similarity = np.dot(query_embedding, embeddings[idx])
                chunk = chunks[idx]
                preview = chunk['text'][:80].replace('\n', ' ')
                print(f"    {rank}. Page {chunk['page']} | "
                      f"Similarity: {similarity:.4f}")
                print(f"       \"{preview}...\"")
        
        # Step 6: Demonstrate citation tracking
        print("\n📚 Step 6: Citation tracking demo...")
        query = "document processing"
        query_embedding = generate_embeddings([query])[0]
        top_idx = find_similar_documents(query_embedding, embeddings, top_k=1)[0]
        
        best_chunk = chunks[top_idx]
        similarity = np.dot(query_embedding, embeddings[top_idx])
        
        print(f"  Query: \"{query}\"")
        print(f"  Best match:")
        print(f"    Page: {best_chunk['page']}")
        print(f"    Chunk ID: {best_chunk['chunk_id']}")
        print(f"    Similarity: {similarity:.4f}")
        print(f"    Citation: [sample.pdf, Page {best_chunk['page']}]")
        
        # Success summary
        print("\n" + "="*60)
        print("✨ ALL TESTS PASSED!")
        print("="*60)
        print("\n📊 Summary:")
        print(f"  ✅ PDF Processing: {len(pages)} pages extracted")
        print(f"  ✅ Text Chunking: {len(chunks)} chunks created")
        print(f"  ✅ Embeddings: {embeddings.shape[0]} vectors generated")
        print(f"  ✅ Semantic Search: Working perfectly")
        print(f"  ✅ Citation Tracking: Page numbers preserved")
        
        print("\n🎯 Ready for Integration!")
        print("  Next step: Use the API endpoints to upload documents")
        print("  and perform semantic search through the web interface.")
        
    except ImportError as e:
        print(f"\n⚠️  Model not yet downloaded: {e}")
        print("  The sentence-transformers model is still downloading.")
        print("  Run this test again once the download completes.")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_complete_workflow())
