export default function About() {
  return (
    <div className="about-page">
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
          <a href="/">Home</a>
          <a href="/pricing">Pricing</a>
          <a href="/about">About</a>
          <a href="/contact">Contact</a>
        </nav>

        <div className="nav-actions">
          <button className="button secondary">Sign In</button>
          <button className="button primary">Get Started</button>
        </div>
      </header>

      <section className="about-hero">
        <div className="section-label">ABOUT US</div>
        <h1>Transforming how researchers work with documents</h1>
        <p>
          DocuMind was born from a simple frustration: spending hours searching through
          research papers for specific information. We knew there had to be a better way.
        </p>
      </section>

      <section className="about-content">
        <div className="about-section">
          <h2>Our Mission</h2>
          <p>
            To empower researchers, students, and professionals with AI-powered tools that
            make document analysis effortless and insightful. We believe knowledge should be
            accessible, not buried in endless pages.
          </p>
        </div>

        <div className="about-section">
          <h2>How It Started</h2>
          <p>
            Founded in 2024 by a team of researchers and AI engineers, DocuMind emerged from
            personal experience with the challenges of academic research. We've helped over
            10,000 users save countless hours and discover insights they never knew existed
            in their documents.
          </p>
        </div>

        <div className="about-values">
          <h2>Our Values</h2>
          <div className="values-grid">
            <div className="value-card">
              <div className="value-icon">🎯</div>
              <h3>Accuracy First</h3>
              <p>Every answer is backed by verified citations from your documents.</p>
            </div>
            <div className="value-card">
              <div className="value-icon">🔒</div>
              <h3>Privacy Matters</h3>
              <p>Your documents stay private. We never use them to train AI models.</p>
            </div>
            <div className="value-card">
              <div className="value-icon">⚡</div>
              <h3>Speed & Efficiency</h3>
              <p>Get insights in seconds, not hours of manual searching.</p>
            </div>
            <div className="value-card">
              <div className="value-icon">🌍</div>
              <h3>Accessible to All</h3>
              <p>Powerful research tools should be available to everyone.</p>
            </div>
          </div>
        </div>
      </section>

      <section className="about-cta">
        <h2>Ready to transform your research?</h2>
        <p>Join thousands of researchers who are already using DocuMind.</p>
        <button className="button primary large">
          Get Started for Free
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8">
            <path d="M5 12h14M14 7l5 5-5 5" />
          </svg>
        </button>
      </section>
    </div>
  );
}
