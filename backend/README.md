# Campus Compass API

FastAPI backend for the Campus Compass student and staff portal. See the [root README](../README.md) for architecture, Supabase migrations, environment variables, local setup, and Render/Vercel deployment instructions.

Quick start from this directory:

```powershell
Copy-Item .env.example .env
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Configure the Supabase and OpenRouter credentials in `.env`. The Supabase service-role key and OpenRouter key are server-only secrets. Leave `EMBEDDING_API_KEY` empty to use the local deterministic feature-hashing fallback.
