"""TCO & Token Cost Estimator for scaling AI & Analytics workflows."""

from dataclasses import dataclass


@dataclass
class TCOConfig:
    active_users: int
    queries_per_user_per_day: float
    working_days_per_month: int = 22
    avg_input_tokens: int = 2500
    avg_output_tokens: int = 450
    input_cost_per_1m_usd: float = 0.15
    output_cost_per_1m_usd: float = 0.60
    cache_hit_rate: float = 0.25
    infra_fixed_monthly_usd: float = 150.0
    minutes_saved_per_query: float = 8.0
    analyst_hourly_rate_usd: float = 65.0


def estimate_tco(cfg: TCOConfig) -> dict:
    """Calculate monthly query volume, LLM token cost, total cost, and ROI."""
    monthly_queries = cfg.active_users * cfg.queries_per_user_per_day * cfg.working_days_per_month
    billable_queries = monthly_queries * (1.0 - cfg.cache_hit_rate)

    input_cost = (billable_queries * cfg.avg_input_tokens / 1_000_000) * cfg.input_cost_per_1m_usd
    output_cost = (billable_queries * cfg.avg_output_tokens / 1_000_000) * cfg.output_cost_per_1m_usd
    llm_cost = input_cost + output_cost
    total_monthly_cost = llm_cost + cfg.infra_fixed_monthly_usd

    hours_saved = (monthly_queries * cfg.minutes_saved_per_query) / 60.0
    gross_value_usd = hours_saved * cfg.analyst_hourly_rate_usd
    net_monthly_value = gross_value_usd - total_monthly_cost
    roi_multiple = (gross_value_usd / total_monthly_cost) if total_monthly_cost > 0 else 0.0

    return {
        "monthly_queries": round(monthly_queries),
        "billable_queries": round(billable_queries),
        "monthly_llm_cost_usd": round(llm_cost, 2),
        "total_monthly_cost_usd": round(total_monthly_cost, 2),
        "cost_per_query_usd": round(total_monthly_cost / monthly_queries, 4) if monthly_queries else 0.0,
        "analyst_hours_saved": round(hours_saved, 1),
        "gross_value_usd": round(gross_value_usd, 2),
        "net_monthly_value_usd": round(net_monthly_value, 2),
        "roi_multiple": round(roi_multiple, 1),
    }


PRESETS = {
    "Small Team (50 users)": TCOConfig(active_users=50, queries_per_user_per_day=3.0, infra_fixed_monthly_usd=75.0),
    "Mid-Market (250 users)": TCOConfig(active_users=250, queries_per_user_per_day=4.0, infra_fixed_monthly_usd=250.0),
    "Enterprise (1,000 users)": TCOConfig(active_users=1000, queries_per_user_per_day=5.0, infra_fixed_monthly_usd=800.0),
}


if __name__ == "__main__":
    print("=== AI & Analytics TCO & ROI Presets ===\n")
    for name, config in PRESETS.items():
        res = estimate_tco(config)
        print(f"--- {name} ---")
        for k, v in res.items():
            print(f"  {k}: {v}")
        print()
