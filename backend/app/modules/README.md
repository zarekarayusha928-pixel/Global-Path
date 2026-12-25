# Backend Modules — Modular Monolith Convention

Only `health/` is implemented in Phase 05 Initialization so no fake business endpoints exist.

Planned modules (added phase by phase per `docs/architecture/backend_architecture.md`):
- `auth` — Signup (age gate), email verify, login/logout, reset, sessions
- `profile` — Student profile, privacy defaults, notification prefs, account deletion
- `provenance` — DataSource registry, review queue, stale-date rules, immutable audit log
- `catalog` — Countries, universities, courses, scholarships, exams, saved/compare
- `finance` — FX rates, proof-of-funds rules, Financial Planner + Decimal engine
- `reality_check` — Deterministic 5-pillar Student Reality Checker
- `applications` — Applications, checklists, SOP/LOR trackers, deadline timeline
- `documents` — Private Document Vault (non-public storage, magic-byte/size validation, signed URLs)
- `visa` — Country visa guides & student readiness checklists
- `community` — P2 mentors, opt-in requests, participant-only chat, discussions, report/block
- `ai` — P1 RAG (`pgvector`), citations, uncertainty fallback, guardrails
- `notifications` — In-app alerts & optional email reminder dispatch
- `admin` — RBAC-protected console APIs

Each module follows: `router.py` → `service.py` → `repository.py` → `models.py` (with pure `engine.py` for deterministic math/rules).
