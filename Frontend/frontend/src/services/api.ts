const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

interface ApiResponse<T> {
  data?: T;
  error?: string;
}

// Type definitions
interface Document {
  filename: string;
  pages: number;
  chunks: number;
  message: string;
}

interface SearchResult {
  score: number;
  page: number;
  text: string;
}

class ApiService {
  private baseUrl: string;

  constructor(baseUrl: string) {
    this.baseUrl = baseUrl;
  }

  private async request<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<ApiResponse<T>> {
    try {
      const response = await fetch(`${this.baseUrl}${endpoint}`, {
        ...options,
        headers: {
          ...options.headers,
        },
      });

      if (!response.ok) {
        const error = await response.json();
        return { error: error.detail || 'An error occurred' };
      }

      const data = await response.json();
      return { data };
    } catch (error) {
      return { error: 'Network error. Please try again.' };
    }
  }

  // Health check
  async healthCheck() {
    return this.request<{ status: string }>('/health');
  }

  // Upload document (no auth needed!)
  async uploadDocument(file: File) {
    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await fetch(`${this.baseUrl}/api/upload`, {
        method: 'POST',
        body: formData,
      });

      if (!response.ok) {
        const error = await response.json();
        return { error: error.detail || 'Upload failed' };
      }

      const data = await response.json();
      return { data };
    } catch (error) {
      return { error: 'Network error. Please try again.' };
    }
  }

  // Search documents (no auth needed!)
  async searchDocuments(query: string, topK: number = 5) {
    return this.request<SearchResult[]>('/api/search', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ query, top_k: topK }),
    });
  }

  // Get status
  async getStatus() {
    return this.request<{
      ready: boolean;
      message: string;
      document: Document | null;
      index_size: number;
    }>('/api/status');
  }

  // Clear document
  async clearDocument() {
    return this.request<{ message: string }>('/api/document', {
      method: 'DELETE',
    });
  }
}

export const api = new ApiService(API_BASE_URL);
export default api;
export type { Document, SearchResult };
