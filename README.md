# VerityAI – Fake News Credibility Assistant

A Django application that uses the Google Gemini API (not a locally trained ML model) to provide a cautious, preliminary assessment of news content.

## Features
- User registration, login and logout
- Headline, article text and optional URL submission
- Gemini-generated preliminary label: Likely credible, Likely misleading or Inconclusive
- Confidence estimate, summary, reasoning, claims to verify and suggested verification steps
- SQLite analysis history, user dashboard and Django admin
- Responsive HTML, CSS and JavaScript interface

> **Important:** This is not a definitive fact-checking system. Gemini can make mistakes and may lack current information. It does not independently verify the submitted URL. Treat results as a research aid and verify consequential claims through primary documents and multiple reputable sources.

## Stack
Python, Django, Google Gemini API (`google-genai`), SQLite, HTML, CSS, JavaScript, WhiteNoise, Gunicorn.

## Windows setup
1. Extract the ZIP and open the `fake_news_gemini_django` folder in VS Code.
2. Create and activate a virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
   If PowerShell blocks activation in this terminal:
   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\venv\Scripts\Activate.ps1
   ```
3. Install packages:
   ```powershell
   pip install -r requirements.txt
   ```
4. Create `.env` by copying `.env.example`:
   ```powershell
   Copy-Item .env.example .env
   ```
5. Get an API key from https://aistudio.google.com/app/apikey and put it in `.env`:
   ```env
   GEMINI_API_KEY=your_actual_key
   GEMINI_MODEL=gemini-2.5-flash
   DJANGO_SECRET_KEY=your_long_random_secret
   DJANGO_DEBUG=True
   DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
   ```
   Keep `.env` private; never put the key in JavaScript or GitHub.
6. Create database tables:
   ```powershell
   python manage.py makemigrations detector
   python manage.py migrate
   ```
7. Optional admin account:
   ```powershell
   python manage.py createsuperuser
   ```
8. Start:
   ```powershell
   python manage.py runserver
   ```
   Visit http://127.0.0.1:8000/ and admin at http://127.0.0.1:8000/admin/.

## Deployment (Render/Railway)
Build command:
```bash
pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate
```
Start command:
```bash
gunicorn config.wsgi:application
```
Set environment variables in the host dashboard: `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=False`, `DJANGO_ALLOWED_HOSTS=your-hostname`, `GEMINI_API_KEY`, and `GEMINI_MODEL=gemini-2.5-flash`. SQLite on ephemeral free hosting may be reset after redeploy/recreation; use managed PostgreSQL for persistent production data.
