"""
FAISS-based vector store for fast similarity search
"""
import faiss
import numpy as np


class DocumentSearch:
    """
    Fast similarity search using FAISS vector index.
    Much faster than numpy for large document collections.
    """
    
    def __init__(self):
        self.index = None
        self.chunks = []
    
    def build_index(self, chunks, embeddings):
        """
        Store document embeddings in a FAISS index.
        
        Args:
            chunks: List of document chunk dictionaries
            embeddings: Numpy array of embeddings (n_chunks, embedding_dim)
        """
        embeddings = np.asarray(
            embeddings,
            dtype="float32"
        )
        
        dimension = embeddings.shape[1]
        
        # IndexFlatIP uses inner product for similarity (works with normalized embeddings)
        self.index = faiss.IndexFlatIP(dimension)
        self.index.add(embeddings)
        self.chunks = chunks
        
        print(f"✓ Built FAISS index with {len(chunks)} chunks")
    
    def search(self, query_embedding, top_k=3):
        """
        Find the most relevant document chunks.
        
        Args:
            query_embedding: Embedding vector for the query
            top_k: Number of top results to return
            
        Returns:
            List of dictionaries with score, page, and text
        """
        if self.index is None:
            raise ValueError("Search index has not been built. Call build_index() first.")
        
        query_embedding = np.asarray(
            query_embedding,
            dtype="float32"
        ).reshape(1, -1)
        
        # Search returns (scores, indices)
        scores, indices = self.index.search(
            query_embedding,
            min(top_k, len(self.chunks))
        )
        
        results = []
        for score, index in zip(scores[0], indices[0]):
            if index == -1:  # FAISS returns -1 for empty results
                continue
            
            results.append({
                "score": float(score),
                "page": self.chunks[index]["page"],
                "text": self.chunks[index]["text"],
                "chunk_id": self.chunks[index].get("chunk_id", index)
            })
        
        return results
    
    def add_documents(self, new_chunks, new_embeddings):
        """
        Add more documents to an existing index.
        
        Args:
            new_chunks: List of new chunk dictionaries
            new_embeddings: Embeddings for the new chunks
        """
        if self.index is None:
            raise ValueError("Index not initialized. Use build_index() first.")
        
        new_embeddings = np.asarray(
            new_embeddings,
            dtype="float32"
        )
        
        self.index.add(new_embeddings)
        self.chunks.extend(new_chunks)
        
        print(f"✓ Added {len(new_chunks)} chunks. Total: {len(self.chunks)}")
    
    def save_index(self, filepath):
        """Save the FAISS index to disk."""
        if self.index is None:
            raise ValueError("No index to save")
        
        faiss.write_index(self.index, filepath)
        print(f"✓ Index saved to {filepath}")
    
    def load_index(self, filepath, chunks):
        """
        Load a FAISS index from disk.
        
        Args:
            filepath: Path to the saved index file
            chunks: List of chunk dictionaries (must match the index)
        """
        self.index = faiss.read_index(filepath)
        self.chunks = chunks
        print(f"✓ Index loaded from {filepath}")
    
    def get_stats(self):
        """Get statistics about the index."""
        if self.index is None:
            return {"status": "not_initialized"}
        
        return {
            "status": "ready",
            "total_chunks": self.index.ntotal,
            "dimension": self.index.d,
            "index_type": "IndexFlatIP"
        }


class HybridSearch(DocumentSearch):
    """
    Hybrid search combining semantic (FAISS) and keyword matching.
    """
    
    def search_hybrid(self, query_embedding, query_text, top_k=3, keyword_weight=0.3):
        """
        Search using both semantic similarity and keyword matching.
        
        Args:
            query_embedding: Embedding vector for semantic search
            query_text: Original query text for keyword matching
            top_k: Number of results
            keyword_weight: Weight for keyword scores (0-1)
            
        Returns:
            Combined results sorted by hybrid score
        """
        # Get semantic results
        semantic_results = self.search(query_embedding, top_k=top_k * 2)
        
        # Calculate keyword scores
        query_keywords = set(query_text.lower().split())
        
        for result in semantic_results:
            text_words = set(result["text"].lower().split())
            keyword_overlap = len(query_keywords & text_words) / len(query_keywords)
            
            # Combine scores
            semantic_score = result["score"]
            hybrid_score = (1 - keyword_weight) * semantic_score + keyword_weight * keyword_overlap
            result["hybrid_score"] = hybrid_score
            result["keyword_score"] = keyword_overlap
        
        # Sort by hybrid score
        semantic_results.sort(key=lambda x: x["hybrid_score"], reverse=True)
        
        return semantic_results[:top_k]
