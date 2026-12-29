# AI & Analytics Playbook (Strategy & Architecture)

Decision frameworks, readiness checklists, build-vs.-buy rubrics, and a **TCO & Token Cost Estimator** for Data & AI leaders moving from isolated demos to governed production.

<!-- > 📺 **Watch the Walkthrough:** [YouTube Channel](https://www.youtube.com/@telexhere) -->
> 📝 **Portal:** [telex.here](https://telex.here/articles/ai-analytics-playbook-guide)

---

## Which AI & Analytics Pattern Fits Your Organization?

```mermaid
flowchart TD
    Q1{Are core KPIs<br/>standardized?} -->|No| A1[Fix Semantic Layer First<br/>Use: 03-data-readiness-checklist.md]
    Q1 -->|Yes| Q2{Primary user<br/>workflow?}
    Q2 -->|Self-service Q&A| A2[Governed Text-to-SQL<br/>Repo: governed-text-to-sql-starter]
    Q2 -->|Weekly/Monthly Briefs| A3[Zero-Math KPI Narrator<br/>Repo: ai-kpi-narrator]
    Q2 -->|Model / Prompt Selection| A4[Eval & Benchmark Harness<br/>Repo: ai-eval-and-benchmark-harness]
```

---

## Playbook Contents

| Guide / Tool | Purpose | Audience |
| :--- | :--- | :--- |
| [01 — Architecture Patterns](frameworks/01-architecture-patterns.md) | Compare 4 enterprise patterns (Semantic Copilot, KPI Narrator, Exploratory SQL, Agentic Analyst) | Solutions Architects, Data Leads |
| [02 — Build vs. Buy Rubric](frameworks/02-build-vs-buy-rubric.md) | 7-dimension scoring matrix to decide when to buy BI AI vs. build custom workflows | CTOs, VPs of Data, Procurement |
| [03 — Data Readiness Checklist](frameworks/03-data-readiness-checklist.md) | Pre-flight checklist for KPI definitions, grain hygiene, RLS/CLS, and eval gates | Analytics Engineers, Governance Leads |
| [`tco_estimator.py`](tco_estimator.py) & [`app.py`](app.py) | Interactive **TCO & Token Cost Estimator** (CLI + Streamlit) for 50–1,000+ business users | FinOps, Technical Sales, Finance |

---

## Companion Reference Implementations

1. [**governed-text-to-sql-starter**](https://github.com/telex11/governed-text-to-sql-starter) — YAML semantic layer + read-only DuckDB guardrails + Gemini API
2. [**ai-kpi-narrator**](https://github.com/telex11/ai-kpi-narrator) — Deterministic DuckDB variance math + verified JSON fact-pack executive briefs
3. [**ai-eval-and-benchmark-harness**](https://github.com/telex11/ai-eval-and-benchmark-harness) — Golden eval suite + DuckDB result-set equivalence verifier

---

## Quickstart: Run the TCO & Token Cost Estimator

```bash
git clone https://github.com/telex11/ai-analytics-playbook.git
cd ai-analytics-playbook
pip install -r requirements.txt

# Run CLI presets (Small / Mid-Market / Enterprise)
python tco_estimator.py

# Or launch the interactive Streamlit calculator
streamlit run app.py
```
