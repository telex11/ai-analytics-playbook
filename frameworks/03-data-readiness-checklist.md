# 03 — AI & Analytics Data Readiness Checklist

Do not deploy conversational AI over enterprise data until these four gates are green:

## 1. Metric & Semantic Hygiene
- [ ] Top 15–25 executive KPIs have **one canonical definition** (numerator, denominator, exclusions, fiscal calendar).
- [ ] Common join traps (1-to-many fanouts between `orders` and `order_items`/`shipments`) are documented or pre-aggregated.
- [ ] Cryptic legacy column names (`amt_net_v2_adj`) have human-readable descriptions.

## 2. Security & Execution Guardrails
- [ ] Queries execute with **read-only** permissions (`SELECT` / `WITH` only; DDL/DML blocked).
- [ ] User-level **Row-Level Security (RLS)** and **Column-Level Masking (CLS)** are enforced at runtime—never via a shared admin service account.
- [ ] Every AI-generated number displays the **exact SQL and metric version** used.

## 3. Evaluation & Cost Controls
- [ ] A **golden eval set** of 20–30 real business questions exists with verified reference SQL/results.
- [ ] Prompting/model changes are gated against result-set accuracy (not just syntax validity).
- [ ] Token budgets, query timeouts, and row limits are enforced per request.

## 4. Adoption & Feedback Loop
- [ ] Users can flag wrong answers directly in the UI, feeding failed cases back into the golden eval set.
