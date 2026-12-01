const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

interface ApiResponse<T> {
  data?: T;
  error?: string;
}

// Type definitions
interface User {
  id: number;
  email: string;
  full_name: string;
  created_at: string;
  is_active: boolean;
}

interface Document {
  id: number;
  filename: string;
  file_size: number;
  pages: number;
  upload_date: string;
  status: string;
}

interface Message {
  id: number;
  role: string;
  content: string;
  timestamp: string;
}

interface Conversation {
  id: number;
  document_id: number | null;
  title: string;
  messages: Message[];
  created_at: string;
  updated_at: string;
}

class ApiService {
  private baseUrl: string;
  private token: string | null = null;

  constructor(baseUrl: string) {
    this.baseUrl = baseUrl;
    this.token = localStorage.getItem('access_token');
  }

  setToken(token: string | null) {
    this.token = token;
    if (token) {
      localStorage.setItem('access_token', token);
    } else {
      localStorage.removeItem('access_token');
    }
  }

  getToken(): string | null {
    return this.token;
  }

  private async request<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<ApiResponse<T>> {
    const headers: Record<string, string> = {
      'Content-Type': 'application/json',
      ...(options.headers as Record<string, string>),
    };

    if (this.token) {
      headers['Authorization'] = `Bearer ${this.token}`;
    }

    try {
      const response = await fetch(`${this.baseUrl}${endpoint}`, {
        ...options,
        headers,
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

  // Authentication
  async register(email: string, fullName: string, password: string) {
    const response = await this.request<{ access_token: string; token_type: string }>(
      '/api/auth/register',
      {
        method: 'POST',
        body: JSON.stringify({
          email,
          full_name: fullName,
          password,
        }),
      }
    );

    if (response.data) {
      this.setToken(response.data.access_token);
    }

    return response;
  }

  async login(email: string, password: string) {
    const response = await this.request<{ access_token: string; token_type: string }>(
      '/api/auth/login',
      {
        method: 'POST',
        body: JSON.stringify({ email, password }),
      }
    );

    if (response.data) {
      this.setToken(response.data.access_token);
    }

    return response;
  }

  async getCurrentUser() {
    return this.request<User>('/api/auth/me');
  }

  logout() {
    this.setToken(null);
  }

  // Documents
  async uploadDocument(file: File) {
    const formData = new FormData();
    formData.append('file', file);

    const headers: Record<string, string> = {};
    if (this.token) {
      headers['Authorization'] = `Bearer ${this.token}`;
    }

    try {
      const response = await fetch(`${this.baseUrl}/api/documents/upload`, {
        method: 'POST',
        headers,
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

  async getDocuments() {
    return this.request<{
      documents: Document[];
      count: number;
    }>('/api/documents');
  }

  async getDocument(documentId: number) {
    return this.request<Document>(`/api/documents/${documentId}`);
  }

  async deleteDocument(documentId: number) {
    return this.request<{ message: string }>(`/api/documents/${documentId}`, {
      method: 'DELETE',
    });
  }

  // Conversations
  async createConversation(documentId: number | null, title: string = "New Conversation") {
    return this.request<Conversation>('/api/conversations', {
      method: 'POST',
      body: JSON.stringify({ document_id: documentId, title }),
    });
  }

  async getConversations() {
    return this.request<{
      conversations: Conversation[];
      count: number;
    }>('/api/conversations');
  }

  async addMessage(conversationId: number, content: string) {
    return this.request<Message>(`/api/conversations/${conversationId}/messages`, {
      method: 'POST',
      body: JSON.stringify({ content }),
    });
  }
}

export const api = new ApiService(API_BASE_URL);
export default api;
export type { User, Document, Message, Conversation };
