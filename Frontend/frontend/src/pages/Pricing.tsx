export default function Pricing() {
  const plans = [
    {
      name: "Free",
      price: "$0",
      description: "Perfect for trying out DocuMind",
      features: [
        "Up to 5 documents",
        "10 questions per day",
        "Basic search",
        "Email support",
      ],
      cta: "Get Started",
      popular: false,
    },
    {
      name: "Pro",
      price: "$19",
      period: "/month",
      description: "For researchers and professionals",
      features: [
        "Unlimited documents",
        "Unlimited questions",
        "Advanced AI search",
        "Priority support",
        "Export conversations",
        "API access",
      ],
      cta: "Start Free Trial",
      popular: true,
    },
    {
      name: "Team",
      price: "$49",
      period: "/month",
      description: "For teams and organizations",
      features: [
        "Everything in Pro",
        "Up to 10 team members",
        "Shared document library",
        "Team analytics",
        "Admin controls",
        "Dedicated support",
      ],
      cta: "Contact Sales",
      popular: false,
    },
  ];

  return (
    <div className="pricing-page">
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

      <section className="pricing-hero">
        <div className="section-label">PRICING</div>
        <h1>Choose the plan that's right for you</h1>
        <p>Start free, upgrade when you need more. No credit card required.</p>
      </section>

      <section className="pricing-cards">
        {plans.map((plan) => (
          <div key={plan.name} className={`pricing-card ${plan.popular ? 'popular' : ''}`}>
            {plan.popular && <div className="popular-badge">Most Popular</div>}
            <h3>{plan.name}</h3>
            <div className="price">
              {plan.price}
              {plan.period && <span>{plan.period}</span>}
            </div>
            <p className="description">{plan.description}</p>
            <button className={`button ${plan.popular ? 'primary' : 'secondary'} full`}>
              {plan.cta}
            </button>
            <ul className="features">
              {plan.features.map((feature) => (
                <li key={feature}>
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                    <path d="m5 12 4 4 10-10" />
                  </svg>
                  {feature}
                </li>
              ))}
            </ul>
          </div>
        ))}
      </section>

      <section className="pricing-faq">
        <h2>Frequently Asked Questions</h2>
        <div className="faq-grid">
          <div className="faq-item">
            <h4>Can I change plans later?</h4>
            <p>Yes, you can upgrade or downgrade your plan at any time. Changes take effect immediately.</p>
          </div>
          <div className="faq-item">
            <h4>What payment methods do you accept?</h4>
            <p>We accept all major credit cards, PayPal, and bank transfers for annual plans.</p>
          </div>
          <div className="faq-item">
            <h4>Is there a free trial?</h4>
            <p>Yes! Pro and Team plans include a 14-day free trial. No credit card required.</p>
          </div>
          <div className="faq-item">
            <h4>Can I cancel anytime?</h4>
            <p>Absolutely. Cancel anytime from your account settings. No questions asked.</p>
          </div>
        </div>
      </section>
    </div>
  );
}
