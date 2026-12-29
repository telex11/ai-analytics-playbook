# 02 — Build vs. Buy Rubric for AI & Analytics

Before writing custom agent code—or signing a multi-year BI add-on contract—score your use case across these seven dimensions (1 = favors **Buy**, 5 = favors **Build**):

| Dimension | Favors Buy (Score 1–2) | Favors Build (Score 4–5) |
| :--- | :--- | :--- |
| **1. Workflow Differentiation** | Standard dashboard Q&A and ad-hoc chart generation | Proprietary workflow embedded in your product or vertical |
| **2. Existing BI / Warehouse Stack** | Single warehouse with native AI (e.g., Snowflake/Databricks/Power BI) | Multi-cloud / hybrid stack requiring vendor-neutral control |
| **3. Governance & Audit Needs** | Standard role-based BI permissions suffice | Custom semantic rules, pass-through RLS, or strict audit receipts |
| **4. Model & Cost Control** | Predictable per-seat pricing preferred | Need multi-model routing (Flash vs. Pro) and strict FinOps caps |
| **5. Time-to-Value** | Need live rollout in < 4 weeks | 2–3 month engineering runway available |
| **6. Day-2 Maintenance Capacity** | Lean analytics team without dedicated AI/MLOps engineers | Dedicated AI/Data engineering team to maintain evals & prompts |
| **7. Integration Depth** | Standalone BI portal | Must trigger downstream actions (CRM, Slack, ticketing, MCP tools) |

## Interpreting Your Score (7–35)
- **7–15:** **Buy / Adopt Native** — Use your warehouse or BI platform's built-in AI features first.
- **16–24:** **Hybrid** — Buy the core BI/warehouse layer, but build thin, governed workflows (like a KPI Narrator or Eval Harness) around it.
- **25–35:** **Build Custom** — Invest in a custom semantic control plane, multi-model routing, and CI/CD eval gates.
