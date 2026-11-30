import { Link, useNavigate } from 'react-router-dom';
import { useState } from "react";

export default function Landing() {
  const [email, setEmail] = useState("");
  const navigate = useNavigate();

  const handleGetStarted = () => {
    navigate('/signup');
  };

  const handleSignIn = () => {
    navigate('/signin');
  };

  const handleWatchDemo = () => {
    console.log("Watch demo clicked");
    // TODO: Open demo video modal
    alert("Demo video will be shown here. Coming soon!");
  };

  return (
    <div className="landing">
      {/* Navigation Header */}
      <header className="landing-nav">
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

        <nav>
          <Link to="/">Home</Link>
          <Link to="/pricing">Pricing</Link>
          <Link to="/about">About</Link>
          <Link to="/contact">Contact</Link>
        </nav>

        <div className="nav-actions">
          <button className="theme-button" aria-label="Toggle theme">☼</button>
          <button onClick={handleSignIn} className="button secondary">Sign In</button>
          <button onClick={handleGetStarted} className="button primary">
            Get Started
            <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8">
              <path d="M5 12h14M14 7l5 5-5 5" />
            </svg>
          </button>
        </div>
      </header>

      {/* Hero Section */}
      <section className="hero">
        <div className="hero-copy">
          <div className="eyebrow">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8">
              <path d="m12 2 1.4 5.1L18 9l-4.6 1.9L12 16l-1.4-5.1L6 9l4.6-1.9zM19 15l.7 2.3L22 18l-2.3.7L19 21l-.7-2.3L16 18l2.3-.7z" />
            </svg>
            AI-Powered Research Assistant
          </div>

          <h1>
            Your documents. Understood. <em>Instantly</em>.
          </h1>

          <p>
            Upload research papers, reports, and PDFs. Ask questions, discover insights, and get
            answers backed by references from your documents.
          </p>

          <div className="hero-actions">
            <button onClick={handleGetStarted} className="button primary large">
              Get Started for Free
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8">
                <path d="M5 12h14M14 7l5 5-5 5" />
              </svg>
            </button>
            <button onClick={handleWatchDemo} className="watch-button">
              <span>
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8">
                  <path d="m9 7 8 5-8 5z" />
                </svg>
              </span>
              See How It Works
            </button>
          </div>

          <div className="social-proof">
            <div className="avatar-stack">
              <img src="https://randomuser.me/api/portraits/women/44.jpg" alt="Research professional" />
              <img src="https://randomuser.me/api/portraits/men/32.jpg" alt="Academic researcher" />
              <img src="https://randomuser.me/api/portraits/women/68.jpg" alt="Data scientist" />
              <img src="https://randomuser.me/api/portraits/men/22.jpg" alt="Graduate student" />
            </div>
            Trusted by 10K+ researchers<br />and professionals worldwide
          </div>
        </div>

        <div className="hero-visual">
          {/* Hero Illustration - Document with AI insights */}
          <div className="document-art">
            <span className="glow" />
            <div className="paper back">
              <span /><span /><span /><span /><span /><span /><span /><span /><span /><span />
            </div>
            <div className="paper front">
              <b className="pdf-tag">PDF</b>
              <span /><span /><span /><span /><span /><span /><span /><span />
            </div>
            <div className="lens"><div /></div>
            <div className="result-pill">
              <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8">
                <path d="m12 2 1.4 5.1L18 9l-4.6 1.9L12 16l-1.4-5.1L6 9l4.6-1.9zM19 15l.7 2.3L22 18l-2.3.7L19 21l-.7-2.3L16 18l2.3-.7z" />
              </svg>
              Found 3 relevant sections
            </div>
            <div className="chat-card">
              <div className="chat-label">
                <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8">
                  <path d="m12 2 1.4 5.1L18 9l-4.6 1.9L12 16l-1.4-5.1L6 9l4.6-1.9zM19 15l.7 2.3L22 18l-2.3.7L19 21l-.7-2.3L16 18l2.3-.7z" />
                </svg>
                Ask DocuMind...
              </div>
              <div className="question">What are the key findings of this research?</div>
              <div className="answer">
                <p>The key findings include:</p>
                <ul>
                  <li>Improved performance</li>
                  <li>Better scalability</li>
                  <li>Stronger results overall</li>
                </ul>
                <div className="source"><b>Sources:</b> Page 4, Section 2</div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="feature-section" id="features">
        <div className="section-label">POWERFUL FEATURES</div>
        <h2>Everything you need for smarter research</h2>
        
        <div className="feature-grid">
          <article className="feature-card">
            <div className="feature-icon">
              <svg width="27" height="27" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8">
                <circle cx="10.5" cy="10.5" r="6.5" />
                <path d="m16 16 4.5 4.5" />
              </svg>
            </div>
            <div>
              <h3>Intelligent Document Search</h3>
              <p>Find information by meaning, not just keywords.</p>
            </div>
            <div className="circle-arrow">
              <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8">
                <path d="M5 12h14M14 7l5 5-5 5" />
              </svg>
            </div>
          </article>

          <article className="feature-card">
            <div className="feature-icon">
              <svg width="27" height="27" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8">
                <path d="m12 2 1.4 5.1L18 9l-4.6 1.9L12 16l-1.4-5.1L6 9l4.6-1.9zM19 15l.7 2.3L22 18l-2.3.7L19 21l-.7-2.3L16 18l2.3-.7z" />
              </svg>
            </div>
            <div>
              <h3>AI-Powered Answers</h3>
              <p>Ask questions and get answers based on your documents.</p>
            </div>
            <div className="circle-arrow">
              <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8">
                <path d="M5 12h14M14 7l5 5-5 5" />
              </svg>
            </div>
          </article>

          <article className="feature-card">
            <div className="feature-icon">
              <svg width="27" height="27" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8">
                <path d="M12 2.8 20 6v5.5c0 5-3.4 8-8 9.7-4.6-1.7-8-4.7-8-9.7V6z" />
                <path d="m8.5 12 2.2 2.2 4.8-5" />
              </svg>
            </div>
            <div>
              <h3>Verified Citations</h3>
              <p>Trace answers back to their original pages.</p>
            </div>
            <div className="circle-arrow">
              <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8">
                <path d="M5 12h14M14 7l5 5-5 5" />
              </svg>
            </div>
          </article>
        </div>
      </section>

      {/* How It Works Section */}
      <section className="how-section" id="how-it-works">
        <div className="section-label">HOW IT WORKS</div>
        <h2>Get started in 3 simple steps</h2>
        
        <div className="steps">
          <div className="step">
            <div className="step-icon">
              <b>1</b>
              <svg width="37" height="37" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8">
                <path d="M12 16V4M7.5 8.5 12 4l4.5 4.5" />
                <path d="M4 15.5V20h16v-4.5" />
              </svg>
            </div>
            <strong>Upload your PDF</strong>
            <p>Drag and drop or choose your files.</p>
          </div>

          <div className="step-line" />

          <div className="step">
            <div className="step-icon">
              <b>2</b>
              <svg width="37" height="37" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8">
                <path d="m12 2 1.4 5.1L18 9l-4.6 1.9L12 16l-1.4-5.1L6 9l4.6-1.9zM19 15l.7 2.3L22 18l-2.3.7L19 21l-.7-2.3L16 18l2.3-.7z" />
              </svg>
            </div>
            <strong>DocuMind processes</strong>
            <p>We understand your document using advanced AI.</p>
          </div>

          <div className="step-line" />

          <div className="step">
            <div className="step-icon">
              <b>3</b>
              <svg width="37" height="37" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8">
                <path d="M6 2.5h8l4 4V21H6z" />
                <path d="M14 2.5v5h4M9 12h6M9 16h6" />
              </svg>
            </div>
            <strong>Ask questions</strong>
            <p>Get accurate answers with proper citations.</p>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <div className="cta-strip">
        <div className="book-stack">
          <span /><span /><span />
          <svg width="35" height="35" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8">
            <path d="m12 2 1.4 5.1L18 9l-4.6 1.9L12 16l-1.4-5.1L6 9l4.6-1.9zM19 15l.7 2.3L22 18l-2.3.7L19 21l-.7-2.3L16 18l2.3-.7z" />
          </svg>
        </div>
        <h2>
          Stop searching through pages. <em>Start understanding</em> your documents.
        </h2>
        <button onClick={handleGetStarted} className="button white">
          Try DocuMind
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8">
            <path d="M5 12h14M14 7l5 5-5 5" />
          </svg>
        </button>
      </div>

      {/* Footer */}
      <footer>
        <div>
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
          <small>Research Smarter. With AI.</small>
        </div>
        <div className="footer-links">
          <Link to="/">Home</Link>
          <Link to="/pricing">Pricing</Link>
          <Link to="/about">About</Link>
          <Link to="/contact">Contact</Link>
        </div>
        <small>© 2026 DocuMind. All rights reserved.</small>
      </footer>
    </div>
  );
}
