# GlobalPath — Deployment & Infrastructure Architecture

> **Phase:** Phase 3 — System Architecture  
> **Principle:** Lean, cost-conscious, reproducible **modular monolith** deployment — zero premature Kubernetes or microservices.  
> **Status:** Design complete for review (specific cloud vendor selected before Phase 18 launch)  
> **Last updated:** 24 Dec 2026

---

## 1. Environments

| Environment | Purpose | Data Rules |
|---|---|---|
| **Local Dev** | Developer machines (`docker compose` for PostgreSQL + `pgvector`, optional Redis; local private storage adapter) | Sample/dev fixtures clearly marked non-production. Never real student PII/docs. |
| **Staging / Preview** | Pre-release QA, E2E Playwright runs, WCAG checks, migration testing | Isolated DB, isolated private test bucket, separate API keys, rate-limited test email sink. |
| **Production** | Live student-facing platform | Dedicated encrypted PostgreSQL (+ `pgvector`), private S3-compatible bucket (Block Public Access ON), HTTPS only, automated backups, monitoring, restricted secrets. |

---

## 2. Deployment Architecture Diagram

```mermaid
flowchart TB
    Internet["Students & Admins (HTTPS)"] --> CDN["CDN / TLS Reverse Proxy (e.g., Cloudflare / Nginx / Caddy)"]

    subgraph Compute["Managed App Hosting (Single Repo Monolith)"]
        SPA["Static Frontend Bundle (React + Vite dist/)"]
        API["FastAPI Container (Gunicorn/Uvicorn Workers)"]
        Worker["Optional Worker Process (Same Image — Cron / Redis Jobs)"]
    end

    subgraph ManagedData["Private Data Services"]
        PG[("Managed PostgreSQL + pgvector (Daily Backups + Encryption)")]
        Redis[("Managed Redis (Optional — Enable When Justified)")]
        Bucket[("Private Encrypted S3-Compatible Bucket (Zero Public Access)")]
    end

    subgraph Ops["CI/CD & Observability"]
        CI["Git CI (Lint, Typecheck, Unit/Integration Tests, Build, Audit)"]
        Logs["Structured Logs + Error Tracking (PII/Secret Redacted)"]
        Uptime["Uptime Probe (/health & /ready)"]
    end

    CDN -->|"/"| SPA
    CDN -->|"/api/v1/*"| API
    API --> PG
    API -.-> Redis
    API --> Bucket
    Redis -.-> Worker
    Worker --> PG
    API --> Logs
    Worker --> Logs
    Uptime --> API
    CI -.->|"Deploy after checks pass"| SPA
    CI -.->|"Run Alembic migrate + deploy"| API
```

---

## 3. Hosting Vendor Evaluation Criteria (Vendor Decision Deferred to Phase 18)

Instead of prematurely locking into a paid vendor, evaluate low-cost/managed options matching the exact modular monolith:
- **Static Frontend (`frontend/dist`):** Cloudflare Pages, Vercel, Netlify, or static serve behind Nginx/Caddy.
- **FastAPI Backend (+ optional Worker):** Railway, Render, Fly.io, DigitalOcean App Platform, or a single hardened Linux VPS with Docker Compose + Caddy TLS.
- **PostgreSQL (+ `pgvector`):** Managed PostgreSQL supporting `pgvector` (e.g., Neon, Supabase Postgres, RDS, Cloud SQL, or self-managed Postgres container with automated off-host backups).
- **Private Object Storage:** Cloudflare R2, AWS S3, Backblaze B2, or Supabase private bucket (must support private ACL + signed GET URLs).
- **Transactional Email:** Resend, Postmark, AWS SES, or SMTP relay.

*Important cost rule:* Because GlobalPath's core remains **free**, monitor database storage, egress, and LLM token budgets strictly using per-user rate limits and deterministic-first execution.

---

## 4. CI/CD Pipeline Baseline (Set Up Skeleton in Phase 4)

1. **Pull Request / Push checks:**
   - Frontend: install, TypeScript check (`tsc --noEmit`), lint, Vitest unit/a11y tests, Vite production build.
   - Backend: lint/format (e.g., `ruff`), type check (`mypy`/`pyright` optional), `pytest` unit + integration tests against ephemeral PostgreSQL container.
   - Hygiene: dependency audit (`npm audit` / `pip-audit`) & secret scan.
2. **Release / Deploy sequence:**
   - Build versioned backend container image and frontend static bundle.
   - Back up production DB (or confirm recent automated snapshot).
   - Run `alembic upgrade head` (forward-compatible migrations preferred!).
   - Deploy backend → verify `/health` and `/ready` return `200`.
   - Deploy frontend bundle → verify critical smoke check (`/` + `/api/v1/countries`).
3. **Rollback plan:**
   - Keep previous container image & static bundle artifacts for instant rollback.
   - Write backward-compatible schema migrations (expand → migrate → contract) so code rollback doesn't break the DB.

---

## 5. Backups, Monitoring & Recovery

- **Database backups:** Daily automated encrypted snapshots + off-region retention (minimum 14–30 days in production); run a **real restore drill** to staging before launch (Phase 18).
- **Object storage protection:** Bucket versioning / lifecycle rules aligned with deletion & retention policy (ensure deleted user files are purged per policy).
- **Monitoring:**
  - External uptime monitor hitting `/health` (fast liveness) and `/ready` (DB check).
  - Alerts on elevated `5xx` rate, high API latency, failed background reminder/FX jobs, and DB disk threshold.
  - Zero PII, passwords, tokens, or document contents shipped to error-tracking services.
- **Secrets management:** Stored solely in hosting platform secret manager / untracked `.env` on host; rotated immediately if ever exposed.
