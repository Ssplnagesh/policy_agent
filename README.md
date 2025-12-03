SSPLHR – Agentic HR System (MCP‑ready)

Overview
- Agentic HR app with: payslip calculations, leave management, policy Q&A, approvals (HITL), and login via email + 4‑digit PIN.
- Lightweight scaffold: FastAPI API, in‑memory services, agents, and MCP server stubs you can wire to Model Context Protocol.
- Focus: clarity, comments, and modularity to extend into a production stack.

Quick Start (Streamlit dashboard)
- Python 3.10+
- Create venv (Windows): `py -3.11 -m venv .venv && . .\.venv\Scripts\Activate.ps1`
- Install deps: `pip install -r requirements.txt`
- Seed demo data (optional): `python scripts/seed_demo.py`
- Run UI: `streamlit run apps/streamlit/app.py`
- Pages (sidebar):
  - Employee: balances, leave requests, payslip previews, policy search
  - Admin: periods, approvals, posting (HITL). Non-admins are redirected.
  - Assistant: chat with the agent; persistent history stored under `data/` with a per-user reset button.
- Demo logins: `admin@example.com / 1234`, `alice@example.com / 1111`

SQLite persistence
- Set `USE_SQLITE=1` in your environment to persist state under `data/ssplhr.db`.
- The services use a simple SQLite key–value store; safe for dev.

Agent modes
- Planner: set `AGENT_PLANNER=heuristic|llm|langgraph` (heuristic by default; non-heuristic currently falls back gracefully).
- Tools: set `AGENT_TOOLS=local|mcp` to call tools directly or via stdio MCP-like servers.
- Policy RAG: set `POLICY_RAG=1` to enable a simple term-based RAG search with a positivity gate.

LangGraph + OpenAI planner
- Install deps: `pip install langgraph openai`
- Set env: `AGENT_PLANNER=langgraph` and `OPENAI_API_KEY=...` (optional `OPENAI_MODEL`, default `gpt-4o-mini`).
- The planner infers intent/args and the agent executes tools with existing guardrails.

MCP servers
- Stdio-based servers live under `mcp_servers/` and expose minimal tools. The agent can call them when `AGENT_TOOLS=mcp`.

Scheduler
- Dev scheduler: `python scripts/scheduler.py` (uses `USE_SQLITE=1` by default). Adjust intervals with `ACCRUAL_INTERVAL_SEC` and `PAYROLL_PREVIEW_INTERVAL_SEC`.
 - Use the "HR Assistant (Agent)" section to chat: try "request leave 2024-10-20 to 2024-10-22" or "policy leave carryover" or "preview payslip". Payroll posting is approval‑gated.

Optional: FastAPI (legacy scaffold)
- Run API: `uvicorn apps.api.main:app --reload`
- Swagger: `http://localhost:8000/docs`

Structure
- `apps/api`: FastAPI app and routers.
- `services`: Domain services (auth, HRIS, leave, payroll, policy, approvals).
- `agents`: Orchestrator + specialist agents (policy, payroll, leave).
- `shared`: Models, security (PIN hashing), audit/events, utilities.
- `mcp_servers`: Stubs for MCP servers (HRIS, leave, policy, payroll, comms).
- `mcp.config.json`: Example MCP client configuration mapping to servers.
- `scripts`: Seed and helper scripts.

Notes
- For simplicity, this scaffold uses in‑memory stores. Replace with a DB (e.g., Postgres) before production.
- PINs are hashed using `hashlib.scrypt` (standard library). Add rate limiting and device binding at the API gateway or via a middleware with a shared cache (e.g., Redis) for production.
- MCP servers are stubs and include comments for wiring up to the official Model Context Protocol libraries.

Next Steps
- Replace in‑memory stores with a real persistence layer.
- Add RBAC, rate limiting, device fingerprinting, and optional MFA.
- Flesh out payroll jurisdiction plugins and tax rules.
- Integrate a vector store for policy embeddings and grounded Q&A.
- Wire MCP servers with real tools/resources and register with your agent runtime.
