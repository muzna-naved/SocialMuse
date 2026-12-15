# SocialMuse — AI Social Media Manager

A Streamlit app powered by the Groq API for generating social media captions, hashtags, content ideas, weekly calendars, and rewritten posts.

## Features
- Caption Studio
- Hashtag Lab
- Content Ideas
- Weekly Planner
- Rewrite Studio
- Download generated content as a text file

## Run locally

1. Create and activate a virtual environment.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create `.streamlit/secrets.toml`:

   ```toml
   GROQ_API_KEY = "your_groq_api_key"
   ```

4. Run:

   ```bash
   streamlit run app.py
   ```

Never commit `.streamlit/secrets.toml` or expose your API key.

## Deploy on Streamlit Community Cloud
- Push `app.py`, `requirements.txt`, `.gitignore`, and optionally this README to GitHub.
- Create an app at https://share.streamlit.io/
- Select your repository and `app.py`.
- In Advanced settings → Secrets, add:

  ```toml
  GROQ_API_KEY = "your_groq_api_key"
  ```

The app uses the Groq chat completions API with `llama-3.3-70b-versatile`. Model access and free-tier rate limits are subject to Groq's current account and model availability.
