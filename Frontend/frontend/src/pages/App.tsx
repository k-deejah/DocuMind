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
      const response = await api.uploadDocument(file);
      
      if (response.error) {
        alert(`Upload failed: ${response.error}`);
        setUploading(false);
        return;
      }
      
      const newDoc: Document = {
        id: Date.now(),
        name: file.name,
        size: `${(file.size / 1024 / 1024).toFixed(2)} MB`,
        uploadedAt: new Date().toLocaleString(),
      };
      setDocuments([newDoc, ...documents]);
      setSelectedDoc(newDoc);
      setUploading(false);
      
      setMessages([{
        role: 'assistant',
        content: `✅ "${file.name}" uploaded successfully! Ask me anything about it.`
      }]);
    } catch (error) {
      alert('Upload failed. Please try again.');
      setUploading(false);
    }
  };

  const handleAskQuestion = async () => {
    if (!question.trim() || !selectedDoc) return;

    const newMessages = [
      ...messages,
      { role: 'user' as const, content: question },
    ];
    setMessages(newMessages);
    setQuestion('');
    setSearching(true);

    try {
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
    <div className="app-modern">
      {/* Modern Header */}
      <header className="header-modern">
        <div className="header-content">
          <Link to="/" className="logo-modern">
            <svg className="logo-icon" viewBox="0 0 42 42">
              <path d="M20.5 34c-3.8-4-8.5-4.6-14-3.7V9.5c5.3-.8 10.1.4 14 4.1v20.5Zm1 0c3.8-4 8.5-4.6 14-3.7V9.5c-5.3-.8-10.1.4-14 4.1v20.5Z" />
            </svg>
            <span className="logo-text">DocuMind</span>
          </Link>
          <Link to="/" className="back-link">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <path d="M19 12H5M12 19l-7-7 7-7"/>
            </svg>
            Back to Home
          </Link>
        </div>
      </header>

      <div className="app-grid">
        {/* Sidebar */}
        <aside className="sidebar-modern">
          <div className="sidebar-header">
            <h2 className="sidebar-title">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                <path d="M13 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/>
                <polyline points="13 2 13 9 20 9"/>
              </svg>
              Your Documents
            </h2>
            <label className="upload-btn-modern">
              <input
                type="file"
                accept=".pdf"
                onChange={handleFileUpload}
                style={{ display: 'none' }}
                disabled={uploading}
              />
              <button disabled={uploading}>
                {uploading ? (
                  <>
                    <div className="spinner"></div>
                    Uploading...
                  </>
                ) : (
                  <>
                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                      <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4M17 8l-5-5-5 5M12 3v12"/>
                    </svg>
                    Upload PDF
                  </>
                )}
              </button>
            </label>
          </div>

          <div className="documents-grid">
            {documents.length === 0 ? (
              <div className="empty-docs">
                <svg className="empty-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5">
                  <path d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/>
                </svg>
                <p>No documents yet</p>
                <p className="empty-hint">Upload a PDF to start</p>
              </div>
            ) : (
              documents.map((doc) => (
                <div
                  key={doc.id}
                  className={`doc-card ${selectedDoc?.id === doc.id ? 'active' : ''}`}
                  onClick={() => setSelectedDoc(doc)}
                >
                  <div className="doc-icon-wrapper">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                      <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
                      <polyline points="14 2 14 8 20 8"/>
                      <line x1="16" y1="13" x2="8" y2="13"/>
                      <line x1="16" y1="17" x2="8" y2="17"/>
                      <polyline points="10 9 9 9 8 9"/>
                    </svg>
                  </div>
                  <div className="doc-details">
                    <div className="doc-name">{doc.name}</div>
                    <div className="doc-info">
                      <span>{doc.size}</span>
                      <span className="dot">•</span>
                      <span>{new Date(doc.uploadedAt).toLocaleDateString()}</span>
                    </div>
                  </div>
                  {selectedDoc?.id === doc.id && (
                    <div className="active-badge">
                      <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="3">
                        <polyline points="20 6 9 17 4 12"/>
                      </svg>
                    </div>
                  )}
                </div>
              ))
            )}
          </div>
        </aside>

        {/* Main Chat Area */}
        <main className="main-modern">
          {!selectedDoc ? (
            <div className="welcome-modern">
              <div className="welcome-icon-modern">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5">
                  <circle cx="12" cy="12" r="10"/>
                  <path d="M12 16v-4M12 8h.01"/>
                </svg>
              </div>
              <h1 className="welcome-title">Welcome to DocuMind</h1>
              <p className="welcome-text">Upload a PDF document to start asking questions and get AI-powered answers</p>
              <label className="welcome-upload">
                <input
                  type="file"
                  accept=".pdf"
                  onChange={handleFileUpload}
                  style={{ display: 'none' }}
                  disabled={uploading}
                />
                <button className="btn-primary-large" disabled={uploading}>
                  {uploading ? (
                    <>
                      <div className="spinner"></div>
                      Processing...
                    </>
                  ) : (
                    <>
                      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                        <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4M17 8l-5-5-5 5M12 3v12"/>
                      </svg>
                      Upload Your First PDF
                    </>
                  )}
                </button>
              </label>
            </div>
          ) : (
            <div className="chat-modern">
              <div className="chat-header-modern">
                <div className="chat-doc-info">
                  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                    <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
                    <polyline points="14 2 14 8 20 8"/>
                  </svg>
                  <span>{selectedDoc.name}</span>
                </div>
              </div>

              <div className="messages-modern">
                {messages.length === 0 ? (
                  <div className="chat-empty">
                    <div className="suggestions-grid">
                      <div className="suggestion-card" onClick={() => setQuestion('What is this document about?')}>
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                          <circle cx="12" cy="12" r="10"/>
                          <path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3M12 17h.01"/>
                        </svg>
                        <span>What is this document about?</span>
                      </div>
                      <div className="suggestion-card" onClick={() => setQuestion('Summarize the key points')}>
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                          <path d="M4 6h16M4 12h16M4 18h7"/>
                        </svg>
                        <span>Summarize the key points</span>
                      </div>
                      <div className="suggestion-card" onClick={() => setQuestion('What are the main findings?')}>
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                          <polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/>
                        </svg>
                        <span>What are the main findings?</span>
                      </div>
                    </div>
                  </div>
                ) : (
                  messages.map((msg, idx) => (
                    <div key={idx} className={`message-modern ${msg.role}`}>
                      <div className="message-avatar">
                        {msg.role === 'user' ? (
                          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                            <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/>
                            <circle cx="12" cy="7" r="4"/>
                          </svg>
                        ) : (
                          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                            <path d="m12 2 1.4 5.1L18 9l-4.6 1.9L12 16l-1.4-5.1L6 9l4.6-1.9z"/>
                            <path d="m19 15 .7 2.3L22 18l-2.3.7L19 21l-.7-2.3L16 18l2.3-.7z"/>
                          </svg>
                        )}
                      </div>
                      <div className="message-bubble">
                        {msg.content}
                      </div>
                    </div>
                  ))
                )}
                {searching && (
                  <div className="message-modern assistant">
                    <div className="message-avatar">
                      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                        <path d="m12 2 1.4 5.1L18 9l-4.6 1.9L12 16l-1.4-5.1L6 9l4.6-1.9z"/>
                      </svg>
                    </div>
                    <div className="message-bubble">
                      <div className="typing-indicator">
                        <span></span>
                        <span></span>
                        <span></span>
                      </div>
                    </div>
                  </div>
                )}
              </div>

              <div className="chat-input-modern">
                <input
                  type="text"
                  placeholder="Ask a question about your document..."
                  value={question}
                  onChange={(e) => setQuestion(e.target.value)}
                  onKeyPress={(e) => e.key === 'Enter' && !searching && handleAskQuestion()}
                  disabled={searching}
                />
                <button
                  onClick={handleAskQuestion}
                  disabled={!question.trim() || searching}
                  className="send-btn"
                >
                  {searching ? (
                    <div className="spinner-small"></div>
                  ) : (
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                      <line x1="22" y1="2" x2="11" y2="13"/>
                      <polygon points="22 2 15 22 11 13 2 9 22 2"/>
                    </svg>
                  )}
                </button>
              </div>
            </div>
          )}
        </main>
      </div>
    </div>
  );
}
