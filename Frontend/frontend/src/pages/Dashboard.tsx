import { useAuth } from '../contexts/AuthContext';
import { useNavigate } from 'react-router-dom';

export default function Dashboard() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate('/');
  };

  return (
    <div className="dashboard">
      <header className="dashboard-header">
        <div className="logo">
          <span className="logo-mark">
            <svg viewBox="0 0 42 42">
              <path d="M20.5 34c-3.8-4-8.5-4.6-14-3.7V9.5c5.3-.8 10.1.4 14 4.1v20.5Zm1 0c3.8-4 8.5-4.6 14-3.7V9.5c-5.3-.8-10.1.4-14 4.1v20.5Z" />
              <path d="M10 14c4-.2 7.4 1.1 10.5 4M10 20c4-.2 7.4 1.1 10.5 4M32 14c-4-.2-7.4 1.1-10.5 4M32 20c-4-.2-7.4 1.1-10.5 4M6.5 30.3 4 27V12h2.5M35.5 30.3 38 27V12h-2.5" />
            </svg>
          </span>
          <span>
            Docu<span>Mind</span>
          </span>
        </div>

        <div className="dashboard-nav">
          <span className="user-name">Welcome, {user?.full_name}!</span>
          <button onClick={handleLogout} className="button secondary">
            Sign Out
          </button>
        </div>
      </header>

      <main className="dashboard-content">
        <div className="dashboard-welcome">
          <h1>Welcome to DocuMind! 🎉</h1>
          <p>Your AI-powered document research assistant is ready.</p>
        </div>

        <div className="dashboard-cards">
          <div className="dashboard-card">
            <div className="card-icon">📄</div>
            <h3>Upload Documents</h3>
            <p>Upload your PDF documents to start analyzing</p>
            <button className="button primary">
              Upload PDF
            </button>
          </div>

          <div className="dashboard-card">
            <div className="card-icon">💬</div>
            <h3>Start a Conversation</h3>
            <p>Ask questions about your documents</p>
            <button className="button secondary">
              New Chat
            </button>
          </div>

          <div className="dashboard-card">
            <div className="card-icon">📊</div>
            <h3>View Analytics</h3>
            <p>See insights from your research</p>
            <button className="button secondary">
              View Stats
            </button>
          </div>
        </div>

        <div className="dashboard-info">
          <p><strong>Account Email:</strong> {user?.email}</p>
          <p><strong>Account Created:</strong> {new Date(user?.created_at || '').toLocaleDateString()}</p>
          <p className="text-muted">More features coming soon...</p>
        </div>
      </main>
    </div>
  );
}
