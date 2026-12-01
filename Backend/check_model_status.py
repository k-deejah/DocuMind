"""
Check if the sentence-transformers model is ready
"""
print("Checking DocuMind ML status...\n")

try:
    print("[1/3] Importing embeddings module...")
    from ml.embeddings import generate_embeddings
    print("  OK - Module imported")
    
    print("\n[2/3] Loading model (may download on first run)...")
    test_embedding = generate_embeddings(["test sentence"])
    print(f"  OK - Model loaded")
    print(f"  Embedding shape: {test_embedding.shape}")
    
    print("\n[3/3] Testing similarity...")
    import numpy as np
    emb1 = generate_embeddings(["The cat sits on the mat"])[0]
    emb2 = generate_embeddings(["A feline rests on the rug"])[0]
    similarity = np.dot(emb1, emb2)
    print(f"  OK - Similarity computed: {similarity:.4f}")
    
    print("\n" + "="*50)
    print("SUCCESS! DocuMind ML is ready to use!")
    print("="*50)
    print("\nYou can now:")
    print("  - Upload PDFs via API")
    print("  - Process documents to generate embeddings")
    print("  - Perform semantic search")
    
except ImportError as e:
    print(f"\nERROR: Module import failed")
    print(f"  {e}")
    print("\nSolution: pip install sentence-transformers")
    
except Exception as e:
    print(f"\nERROR: {e}")
    print("\nThis might mean the model is still downloading.")
    print("Wait a few minutes and try again.")
