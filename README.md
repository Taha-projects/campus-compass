# Campus Compass

### Find Your Way. Shape Your Future.

Campus Compass is an inclusive, multilingual academic guidance portal for students navigating university rules, course information, financial aid and administrative processes. It combines published institutional documents with deterministic retrieval and verification so students can get useful answers in familiar languages while keeping human support within reach.

> Portfolio project for inclusive student services. Sample institutions, scholarship records, policy details and the generated prospectus are demonstration data; deployers should replace or validate them against their own institution's official sources.

## The problem

Students can face overlapping barriers when trying to understand higher education: official rules are spread across long PDFs, financial eligibility is difficult to interpret, and guidance may not be accessible in a student's preferred language. Administrative steps often require knowing which forms, offices and deadlines apply. Campus Compass brings these information paths into one accessible workspace and cites published source pages so students can check the underlying material.

## What it does

- **Multi-college knowledge base:** Scope answers to one institution or compare retrieved evidence across seven configured Mumbai colleges. The repository includes a generated 120-page NEP 2020 prospectus compendium and a six-page handbook.
- **Hybrid, source-aware retrieval:** BM25 lexical ranking and vector similarity are fused with Reciprocal Rank Fusion. Published chunks are cached briefly for fast retrieval.
- **Grounded answers:** The assistant is instructed to cite source title and page inline. A deterministic post-generation check validates numeric claims and citations against retrieved chunks and allows one corrective generation when needed.
- **Scholarship discovery:** Eligibility is calculated in the backend against profile fields and scheme criteria. College, Maharashtra state and central government schemes are identified by provider, with links to official portals.
- **Action checklists and human support:** Generate document-grounded checklists, track completion, and escalate unresolved questions through support tickets and staff responses.
- **Distance and commute finder:** Compare approximate distance from Mumbai localities or a supplied location to the configured colleges, with map directions and a route into college-scoped AI chat.
- **Multilingual access:** UI and assistant language options include English, Hindi, Marathi, Gujarati and Tamil. Browser speech recognition and speech synthesis support voice input and read-aloud where the browser provides those APIs.
- **Staff operations:** Staff can upload PDFs as drafts, publish or unpublish them, delete documents, manage scholarships and tickets, and review AI usage and estimated cost.
- **Accessible, responsive interface:** Next.js App Router, Tailwind CSS, light/dark theme, reduced-dependency interactions and a keyboard-friendly responsive layout.

## Architecture

```text
┌────────────────────────────────────────────────────────────────────┐
│ Student / Staff Browser                                            │
│ Next.js 14 App Router · Tailwind · 5 languages · Web Speech APIs   │
│ College selector · comparison · scholarships · checklists · support│
│ Light/dark squash theme · voice input / read aloud                 │
└──────────────────────────┬─────────────────────────────────────────┘
                           │ HTTPS / JSON / Supabase session JWT
                           ▼
┌────────────────────────────────────────────────────────────────────┐
│ FastAPI service                                                    │
│ Auth/role checks · request validation · CORS · sliding-window limits│
│ PDF extraction (PyMuPDF) · profile / scholarship / ticket APIs     │
│ BM25 + vector RRF · groundedness / numeric / citation verification │
└──────────────┬─────────────────────────────────┬───────────────────┘
               │ service-role DB access           │ OpenAI-compatible API
               ▼                                  ▼
┌────────────────────────────┐     ┌─────────────────────────────────┐
│ Supabase                   │     │ OpenRouter                      │
│ Auth + Google OAuth        │     │ nvidia/nemotron-3.5-super-vl:free│
│ PostgreSQL + pgvector      │     │ openrouter/free fallback        │
│ RLS · profiles · documents │     │ Checklist and chat generation   │
│ chunks · scholarships      │     └─────────────────────────────────┘
│ checklists · tickets · logs│
└────────────────────────────┘
```

### Layer breakdown

1. **Frontend:** `frontend/src/app` contains public, authentication, student and staff routes. Shared contexts provide language and theme state; API and Supabase clients live under `frontend/src/lib`. The client uses the public Supabase anon key for Auth and calls FastAPI for privileged or domain operations. Voice capability depends on browser support.
2. **Backend:** `backend/app/main.py` exposes the FastAPI API and `backend/app/colleges.py` holds college scope configuration. PDF pages are extracted with PyMuPDF, embedded locally with a deterministic feature-hashing fallback (or through a configurable OpenAI-compatible embedding service), then stored as 384-dimensional vectors. Retrieval combines BM25 and cosine-vector ranks using RRF. The groundedness verifier checks generated numbers and inline source references. Per-user/IP sliding-window limits protect AI and write endpoints.
3. **Database and identity:** Supabase Auth provides email/password and Google OAuth. PostgreSQL stores profiles, document metadata, page chunks, scholarships, checklists, support tickets and AI usage logs. `pgvector` supports similarity search. RLS is enabled for user-facing data and the staff-only usage-log view; the backend authenticates user JWTs and uses its server-side service-role credential for authorized operations.
4. **Model provider:** OpenRouter provides the configured chat model (`nvidia/nemotron-3.5-super-vl:free` by default), with `openrouter/free` as a routing fallback. AI usage is logged when available; the free model's actual estimated charge is zero, with standard-equivalent savings shown separately. Embeddings need no external key when the local feature-hashing fallback is used.

## Repository layout

```text
backend/
  app/main.py                 FastAPI routes, retrieval and verification
  app/colleges.py             Shared backend college configuration
  requirements.txt
  generate_prospectus.py      Rebuild the long sample prospectus
  create_sample_handbook.py   Rebuild the sample handbook
  .env.example
frontend/
  src/app/                    App Router pages and global styling
  src/components/             Shared navigation, voice and interaction UI
  src/context/                Language and theme providers
  src/lib/                    API, Supabase and college configuration
  .env.example
supabase/
  schema.sql                  Core profiles, documents, chunks, RAG RPC and RLS
  schema_sprint2.sql          Scholarships, checklists, tickets and profile fields
  schema_colleges.sql         College scopes and scholarship provenance/sample data
  schema_usage.sql            AI token and cost analytics
sample_docs/
  College_Handbook_2026.pdf
  University_Prospectus_2026_120Pages.pdf
```

## Database schema summary

Apply the SQL files in order in the Supabase SQL Editor:

1. `supabase/schema.sql` enables `pgvector`, creates profiles/documents/document chunks, profile creation trigger, published-document vector RPC and baseline RLS.
2. `supabase/schema_sprint2.sql` adds profile income, scholarships, checklists, support tickets and response records, with policies and initial scheme data.
3. `supabase/schema_colleges.sql` adds document college scope and scholarship provider scope, then seeds college and government examples.
4. `supabase/schema_usage.sql` creates staff-readable AI usage analytics.

Configure Supabase Auth providers for Email and Google. Set the allowed site URL and redirect URLs to the local and deployed frontend origins, including `/auth/callback`. Staff accounts should be provisioned through a trusted administrative path and assigned `STAFF` in `profiles`; public registration creates students only.

## Local development

### Requirements

- Python 3.10 or later
- Node.js 20 or later and npm
- A Supabase project with the schemas above applied
- An OpenRouter API key for chat and checklist generation

### 1. Configure environment files

```powershell
Copy-Item backend/.env.example backend/.env
Copy-Item frontend/.env.example frontend/.env.local
```

Fill in these values:

| File | Variable | Purpose |
| --- | --- | --- |
| `backend/.env` | `SUPABASE_URL` | Supabase project URL |
| `backend/.env` | `SUPABASE_ANON_KEY` | Used to verify user JWTs |
| `backend/.env` | `SUPABASE_SERVICE_ROLE_KEY` | Server-only database operations; never expose to the browser |
| `backend/.env` | `OPENROUTER_API_KEY` | Chat/checklist model access |
| `backend/.env` | `OPENROUTER_MODEL` | Defaults to `nvidia/nemotron-3.5-super-vl:free` |
| `backend/.env` | `EMBEDDING_API_URL`, `EMBEDDING_API_KEY`, `EMBEDDING_MODEL` | Optional OpenAI-compatible embedding endpoint. If the key is empty, deterministic local feature hashing is used. |
| `backend/.env` | `FRONTEND_ORIGIN` | Comma-separated allowed frontend origins; local default is `http://localhost:3000` |
| `backend/.env` | `MAX_UPLOAD_MB` | Maximum PDF upload size; defaults to 20 MB |
| `frontend/.env.local` | `NEXT_PUBLIC_SUPABASE_URL`, `NEXT_PUBLIC_SUPABASE_ANON_KEY` | Browser Supabase Auth configuration |
| `frontend/.env.local` | `NEXT_PUBLIC_API_URL` | FastAPI base URL, e.g. `http://127.0.0.1:8000` |

Only put the anon key in the frontend. Keep service-role and OpenRouter keys in the backend environment. `.env` files are ignored by Git; example files contain placeholders.

### 2. Start the API

```powershell
cd backend
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

On macOS/Linux, use `python3 -m venv .venv` and `source .venv/bin/activate`. API docs are available at `http://127.0.0.1:8000/docs`.

### 3. Start the frontend

In a second terminal from the repository root:

```powershell
cd frontend
npm install
npm run dev
```

Open `http://localhost:3000`. Staff routes require a user whose database profile has role `STAFF`.

### 4. Load sample documents

In the staff portal, upload a PDF, select its college scope, and publish it to make its extracted page chunks searchable. The repository includes the handbook and 120-page prospectus in `sample_docs/`. To regenerate them, run the corresponding Python scripts from the project root after installing the backend requirements.

## Deployment

### Supabase

1. Create a project and apply the SQL migrations in the listed order.
2. Configure email and Google OAuth, site URL, and callback URLs for local and production frontend domains.
3. Create/provision staff users securely. Review RLS policies and keep the service-role key server-only.

### Render (FastAPI)

Create a Render Web Service from this repository with **Root Directory** `backend`.

- Runtime: Python
- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- Add the backend environment variables from the table above. Set `FRONTEND_ORIGIN` to the deployed Vercel origin (and optionally local origin during development).
- Confirm the Render health endpoint responds at `/health` and configure a persistent production secret store through Render environment settings.

### Vercel (Next.js)

Import the repository into Vercel and set **Root Directory** to `frontend`.

- Add `NEXT_PUBLIC_SUPABASE_URL`, `NEXT_PUBLIC_SUPABASE_ANON_KEY`, and `NEXT_PUBLIC_API_URL` (the public Render API URL).
- Configure the Supabase Auth redirect allowlist to include `https://<your-vercel-domain>/auth/callback`.
- Redeploy after environment or OAuth redirect changes.

## Security and operational notes

- Server-side Pydantic constraints validate request sizes and ranges; scholarship URLs are restricted to HTTP(S), and PDF uploads require a `.pdf` filename, PDF signature and configured size limit.
- FastAPI uses explicit CORS methods/headers, generic internal-error responses and in-memory sliding-window rate limits. For multi-instance production scale, replace in-memory limits and the short-lived retrieval cache with shared infrastructure.
- JWT role checks guard student and staff APIs. Staff-only document, scholarship, support and usage operations are enforced in the backend.
- Next.js applies frame, MIME-sniffing, referrer, permissions and HSTS headers. Microphone and geolocation permissions are retained for the voice and commute features.
- Use HTTPS, rotate secrets if they have ever been exposed, restrict Supabase redirect origins, and avoid committing `.env`, `.env.local`, service-role keys, API keys, browser profiles or generated scratch data.
- The local embedding fallback is deterministic signed feature hashing, not a semantic embedding model. For higher semantic recall, configure a compatible embedding endpoint and use the same 384-dimensional model for indexing and queries.

## Portfolio links

- GitHub profile: [Taha-projects](https://github.com/Taha-projects)
- Repository: [Taha-projects/campus-compass](https://github.com/Taha-projects/campus-compass)
