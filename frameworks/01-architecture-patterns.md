# 01 — Enterprise AI & Analytics Architecture Patterns

Choosing the right pattern matters more than choosing the latest model. Below are the four primary patterns used in production today:

| Pattern | How It Works | Best Fit | Key Watchout |
| :--- | :--- | :--- | :--- |
| **1. Governed Semantic Copilot** | LLM maps natural language to certified metrics in a semantic layer; deterministic engine generates SQL | Finance, RevOps, executive self-service BI | Requires upfront KPI modeling (`metrics.yaml` / Semantic Views) |
| **2. Zero-Math KPI Narrator** | SQL/DuckDB computes period-over-period variance & segment drivers first; LLM narrates only the verified JSON fact pack | Weekly/Monthly Business Reviews (WBR/MBR), automated Slack/email briefs | Narrative quality depends on clean dimension slicing |
| **3. Exploratory Text-to-SQL** | LLM writes raw SQL directly against `INFORMATION_SCHEMA` with read-only guardrails | Technical analysts doing ad-hoc data discovery | High silent join-fanout & metric-drift risk for non-technical users |
| **4. Multi-Step Agentic Analyst** | Agent plans multi-query investigations, runs Python/SQL in a sandbox, and synthesizes findings | Deep root-cause investigations by data teams | Highest latency, token cost ("autonomy tax"), and variance |

## Rule of Thumb
- Start business users on **Pattern 1** or **Pattern 2** (deterministic math + high trust).
- Reserve **Pattern 3** and **Pattern 4** for analysts who can inspect the generated SQL and catch subtle grain errors.
