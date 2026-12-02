import { useState } from 'react';
import { Link } from 'react-router-dom';
import api from '../services/api';

interface Document {
  id: number;
  name: string;
  size: string;
  uploadedAt: string;
}

export default function App() {
  const [documents, setDocuments] = useState<Document[]>([]);
  const [uploading, setUploading] = useState(false);
  const [selectedDoc, setSelectedDoc] = useState<Document | null>(null);
  const [question, setQuestion] = useState('');
  const [messages, setMessages] = useState<{ role: 'user' | 'assistant'; content: string }[]>([]);
  const [searching, setSearching] = useState(false);

  const handleFileUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;

    setUploading(true);
    
    try {
      // Upload to backend
      const response = await api.uploadDocument(file);
      
      if (response.error) {
        alert(`Upload failed: ${response.error}`);
        setUploading(false);
        return;
      }
      
      // Add to documents list
      const newDoc: Document = {
        id: Date.now(),
        name: file.name,
        size: `${(file.size / 1024 / 1024).toFixed(2)} MB`,
        uploadedAt: new Date().toLocaleString(),
      };
      setDocuments([newDoc, ...documents]);
      setSelectedDoc(newDoc);
      setUploading(false);
      
      // Success message
      setMessages([{
        role: 'assistant',
        content: `✅ "${file.name}" uploaded successfully! You can now ask questions about it.`
      }]);
    } catch (error) {
      alert('Upload failed. Please try again.');
      setUploading(false);
    }
  };

  const handleAskQuestion = async () => {
    if (!question.trim() || !selectedDoc) return;

    // Add user message
    const newMessages = [
      ...messages,
      { role: 'user' as const, content: question },
    ];
    setMessages(newMessages);
    setQuestion('');
    setSearching(true);

    try {
      // Search using backend
      const response = await api.searchDocuments(question, 3);
      
      if (response.error) {
        setMessages([
          ...newMessages,
          {
            role: 'assistant' as const,
            content: `❌ Search failed: ${response.error}`
          }
        ]);
        setSearching(false);
        return;
      }
      
      if (!response.data || response.data.length === 0) {
        setMessages([
          ...newMessages,
          {
            role: 'assistant' as const,
            content: `🤔 I couldn't find relevant information about "${question}" in the document.`
          }
        ]);
        setSearching(false);
        return;
      }
      
      // Format results
      const results = response.data;
      let answer = `I found ${results.length} relevant section(s):\n\n`;
      
      results.forEach((result, index) => {
        answer += `**Result ${index + 1}** (Page ${result.page}, Score: ${result.score.toFixed(2)})\n`;
        answer += `${result.text}\n\n`;
      });
      
      setMessages([
        ...newMessages,
        {
          role: 'assistant' as const,
          content: answer
        }
      ]);
      setSearching(false);
    } catch (error) {
      setMessages([
        ...newMessages,
        {
          role: 'assistant' as const,
          content: '❌ Search failed. Please try again.'
        }
      ]);
      setSearching(false);
    }
  };

  return (
    <div className="app-container">
      {/* Header */}
      <header className="app-header">
        <Link to="/" className="logo">
          <span className="logo-mark">
            <svg viewBox="0 0 42 42">
              <path d="M20.5 34c-3.8-4-8.5-4.6-14-3.7V9.5c5.3-.8 10.1.4 14 4.1v20.5Zm1 0c3.8-4 8.5-4.6 14-3.7V9.5c-5.3-.8-10.1.4-14 4.1v20.5Z" />
              <path d="M10 14c4-.2 7.4 1.1 10.5 4M10 20c4-.2 7.4 1.1 10.5 4M32 14c-4-.2-7.4 1.1-10.5 4M32 20c-4-.2-7.4 1.1-10.5 4M6.5 30.3 4 27V12h2.5M35.5 30.3 38 27V12h-2.5" />
            </svg>
          </span>
          <span>
            Docu<span>Mind</span>
          </span>
        </Link>
        <div className="header-actions">
          <Link to="/" className="button secondary">
            ← Back to Home
          </Link>
        </div>
      </header>

      <div className="app-layout">
        {/* Sidebar - Documents */}
        <aside className="sidebar">
          <div className="sidebar-header">
            <h2>📚 Documents</h2>
            <label className="upload-button">
              <input
                type="file"
                accept=".pdf"
                onChange={handleFileUpload}
                style={{ display: 'none' }}
              />
              <button className="button primary small" disabled={uploading}>
                {uploading ? '⏳ Uploading...' : '+ Upload PDF'}
              </button>
            </label>
          </div>

          <div className="documents-list">
            {documents.length === 0 ? (
              <div className="empty-state">
                <p>No documents yet</p>
                <p className="text-muted">Upload a PDF to get started</p>
              </div>
            ) : (
              documents.map((doc) => (
                <div
                  key={doc.id}
                  className={`document-item ${selectedDoc?.id === doc.id ? 'active' : ''}`}
                  onClick={() => setSelectedDoc(doc)}
                >
                  <div className="doc-icon">📄</div>
                  <div className="doc-info">
                    <div className="doc-name">{doc.name}</div>
                    <div className="doc-meta">
                      {doc.size} • {doc.uploadedAt}
                    </div>
                  </div>
                </div>
              ))
            )}
          </div>
        </aside>

        {/* Main Area - Chat */}
        <main className="main-area">
          {!selectedDoc ? (
            <div className="welcome-screen">
              <div className="welcome-icon">🎯</div>
              <h1>Welcome to DocuMind</h1>
              <p>Upload a PDF document to start asking questions</p>
              <label className="upload-button-large">
                <input
                  type="file"
                  accept=".pdf"
                  onChange={handleFileUpload}
                  style={{ display: 'none' }}
                />
                <button className="button primary large">
                  {uploading ? '⏳ Uploading...' : '📤 Upload Your First PDF'}
                </button>
              </label>
            </div>
          ) : (
            <div className="chat-area">
              <div className="chat-header">
                <h3>💬 Chat with: {selectedDoc.name}</h3>
              </div>

              <div className="messages">
                {messages.length === 0 ? (
                  <div className="empty-chat">
                    <p>Ask questions about your document!</p>
                    <div className="sample-questions">
                      <p className="text-muted">Try asking:</p>
                      <button className="sample-q" onClick={() => setQuestion('What is this document about?')}>
                        "What is this document about?"
                      </button>
                      <button className="sample-q" onClick={() => setQuestion('Summarize the key findings')}>
                        "Summarize the key findings"
                      </button>
                    </div>
                  </div>
                ) : (
                  messages.map((msg, idx) => (
                    <div key={idx} className={`message ${msg.role}`}>
                      <div className="message-avatar">
                        {msg.role === 'user' ? '👤' : '🤖'}
                      </div>
                      <div className="message-content">{msg.content}</div>
                    </div>
                  ))
                )}
              </div>

              <div className="chat-input">
                <input
                  type="text"
                  placeholder="Ask a question about your document..."
                  value={question}
                  onChange={(e) => setQuestion(e.target.value)}
                  onKeyPress={(e) => e.key === 'Enter' && handleAskQuestion()}
                />
                <button
                  className="button primary"
                  onClick={handleAskQuestion}
                  disabled={!question.trim()}
                >
                  Send
                </button>
              </div>
            </div>
          )}
        </main>
      </div>
    </div>
  );
}
