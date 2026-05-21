# 🔐 OAuth Error Explainer

AI-powered debugging tool for OAuth 2.0, OIDC, and SAML errors.

## What it does
Paste any OAuth or SAML error message and get an instant plain-English
explanation, root cause analysis, and fix instructions powered by Claude.

## Tech stack
- Python
- Anthropic Claude API
- Streamlit

## How to run locally
1. Clone this repo
2. Create a virtual environment: python -m venv venv
3. Activate it: source venv/bin/activate
4. Install dependencies: pip install -r requirements.txt
5. Set your API key: export ANTHROPIC_API_KEY=your_key_here
6. Run: streamlit run app.py