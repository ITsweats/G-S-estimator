# Gold & Silver Estimation Platform — Infrastructure Overview

## Project Goal

A web platform focused on providing accurate gold and silver estimations using live market pricing data, backend calculations, and persistent database storage.

---

# Core Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Next.js + React + TypeScript |
| Styling | Tailwind CSS |
| Backend | Python FastAPI |
| Database | Supabase PostgreSQL |
| Frontend Hosting | Vercel |
| Backend Hosting | Railway |
| Version Control | GitHub |
| Development Environment | VS Code |
| Runtime | Node.js + Python |
| External Services | Gold/Silver Pricing API |

---

# Purpose of Each Component

| Component | Purpose |
|---|---|
| VS Code | Local development environment |
| GitHub | Stores and versions source code |
| Vercel | Hosts frontend application |
| Railway | Hosts Python backend server |
| Supabase | Hosts and manages PostgreSQL database |
| PostgreSQL | Stores application data |
| FastAPI | Backend API framework |
| Next.js | Frontend framework |
| TypeScript | Type-safe frontend development |
| Gold/Silver API | Provides live market pricing |

---

# System Architecture

```text
User
 ↓
Frontend (Next.js on Vercel)
 ↓
Python FastAPI Backend (Railway)
 ↓
Supabase PostgreSQL Database
 ↓
External Gold/Silver Pricing API
```

---

# Frontend Responsibilities

The frontend is responsible for:

- User interface
- Forms and calculators
- Displaying pricing information
- Dashboard views
- Sending requests to backend APIs

Frontend technologies:

- React
- Next.js
- TypeScript
- Tailwind CSS

Frontend hosting:

- Vercel

---

# Backend Responsibilities

The backend is responsible for:

- Calling external metals pricing APIs
- Hiding API keys and secrets
- Running estimation calculations
- Handling business logic
- Reading/writing database records
- Returning JSON responses to frontend

Backend technologies:

- Python
- FastAPI

Backend hosting:

- Railway

---

# Database Responsibilities

The database stores:

- User accounts
- Saved estimates
- Pricing history
- API logs
- User preferences
- Historical calculations

Database platform:

- Supabase

Database engine:

- PostgreSQL

---

# Deployment Flow

## Local Development

Frontend:

```bash
npm run dev
```

Backend:

```bash
uvicorn main:app --reload
```

---

## Development Workflow

```text
VS Code
↓
Write code locally
↓
Push code to GitHub
↓
Automatic deployments occur
```

---

# Frontend Deployment Flow

```text
GitHub Repository
↓
Vercel detects frontend updates
↓
Frontend automatically builds
↓
Website updates live
```

---

# Backend Deployment Flow

```text
GitHub Repository
↓
Railway detects backend updates
↓
FastAPI server deploys automatically
↓
Backend API updates live
```

---

# Environment Variables

Sensitive credentials should be stored in environment variables.

Example:

```env
METALS_API_KEY=
METALS_API_URL=

NEXT_PUBLIC_SUPABASE_URL=
NEXT_PUBLIC_SUPABASE_ANON_KEY=

SUPABASE_SERVICE_ROLE_KEY=
DATABASE_URL=
```

Important:
- `NEXT_PUBLIC_*` variables are accessible to the frontend
- Secret API keys should remain backend-only

---

# Recommended Project Structure

```text
project-root/
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── next.config.js
│
├── backend/
│   ├── app/
│   ├── main.py
│   ├── requirements.txt
│   └── .env
│
└── README.md
```

---

# Example Backend API Endpoints

```text
GET /gold-price
GET /silver-price
POST /estimate
GET /history
```

---

# Typical Request Flow

```text
User enters gold weight
↓
Frontend sends request to FastAPI backend
↓
Backend retrieves live market pricing
↓
Backend performs calculations
↓
Backend optionally stores estimate in Supabase
↓
Frontend displays final estimate
```

---

# Why This Stack

This setup provides:

- Modern scalable architecture
- Separation between frontend and backend
- Secure API key handling
- Professional deployment workflow
- Automatic deployments
- Cloud-hosted infrastructure
- Strong scalability for future growth

without requiring manual server management.

This project uses a simple CI/CD workflow. Code is pushed to GitHub, where Vercel automatically deploys the frontend and Railway automatically deploys the Python FastAPI backend. As the project grows, GitHub Actions can be added to run tests, linting, and build checks before deployment.