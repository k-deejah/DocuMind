import { useState } from 'react';

export default function Contact() {
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    subject: '',
    message: '',
  });
  const [submitted, setSubmitted] = useState(false);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    // TODO: Implement actual form submission
    console.log('Form submitted:', formData);
    setSubmitted(true);
    setTimeout(() => setSubmitted(false), 3000);
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement | HTMLSelectElement>) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  return (
    <div className="contact-page">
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

      <section className="contact-hero">
        <div className="section-label">CONTACT US</div>
        <h1>Get in Touch</h1>
        <p>Have a question? We'd love to hear from you. Send us a message and we'll respond as soon as possible.</p>
      </section>

      <section className="contact-content">
        <div className="contact-grid">
          <div className="contact-info">
            <h3>Contact Information</h3>
            <div className="contact-item">
              <div className="contact-icon">📧</div>
              <div>
                <h4>Email</h4>
                <p>support@documind.com</p>
              </div>
            </div>
            <div className="contact-item">
              <div className="contact-icon">💬</div>
              <div>
                <h4>Live Chat</h4>
                <p>Available Mon-Fri, 9am-5pm EST</p>
              </div>
            </div>
            <div className="contact-item">
              <div className="contact-icon">📍</div>
              <div>
                <h4>Office</h4>
                <p>123 Research Avenue<br />Innovation District<br />San Francisco, CA 94103</p>
              </div>
            </div>
            <div className="social-links">
              <h4>Follow Us</h4>
              <div className="social-icons">
                <a href="#" aria-label="Twitter">𝕏</a>
                <a href="#" aria-label="LinkedIn">in</a>
                <a href="#" aria-label="GitHub">GitHub</a>
              </div>
            </div>
          </div>

          <div className="contact-form-container">
            <form onSubmit={handleSubmit} className="contact-form">
              <div className="form-group">
                <label htmlFor="name">Name</label>
                <input
                  type="text"
                  id="name"
                  name="name"
                  value={formData.name}
                  onChange={handleChange}
                  required
                  placeholder="Your name"
                />
              </div>

              <div className="form-group">
                <label htmlFor="email">Email</label>
                <input
                  type="email"
                  id="email"
                  name="email"
                  value={formData.email}
                  onChange={handleChange}
                  required
                  placeholder="you@example.com"
                />
              </div>

              <div className="form-group">
                <label htmlFor="subject">Subject</label>
                <select
                  id="subject"
                  name="subject"
                  value={formData.subject}
                  onChange={handleChange}
                  required
                >
                  <option value="">Select a subject</option>
                  <option value="general">General Inquiry</option>
                  <option value="support">Technical Support</option>
                  <option value="sales">Sales Question</option>
                  <option value="feedback">Feedback</option>
                  <option value="other">Other</option>
                </select>
              </div>

              <div className="form-group">
                <label htmlFor="message">Message</label>
                <textarea
                  id="message"
                  name="message"
                  value={formData.message}
                  onChange={handleChange}
                  required
                  rows={6}
                  placeholder="Tell us how we can help..."
                />
              </div>

              <button type="submit" className="button primary full">
                {submitted ? 'Message Sent! ✓' : 'Send Message'}
              </button>
            </form>
          </div>
        </div>
      </section>
    </div>
  );
}
