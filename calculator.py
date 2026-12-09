#!/usr/bin/env python3
"""Zero-dependency CLI calculator comparing 2026 AI subscriptions vs pay-as-you-go API token costs.

Usage:
    python calculator.py --turns 40 --days 22 --input-tokens 3500 --output-tokens 600 --rate 7.25
"""

import argparse

PLANS = {
    "chatgpt_plus": {"label": "ChatGPT Plus", "monthly_usd": 20.0, "in_per_m": 2.50, "out_per_m": 10.00},
    "google_ai_pro": {"label": "Google AI Pro (Gemini)", "monthly_usd": 19.99, "in_per_m": 1.25, "out_per_m": 10.00},
    "claude_pro": {"label": "Claude Pro", "monthly_usd": 20.0, "in_per_m": 3.00, "out_per_m": 15.00},
}


def estimate_monthly_api_usd(turns_per_day: int, active_days: int, avg_input_tokens: int, avg_output_tokens: int,
                             in_per_m: float, out_per_m: float) -> float:
    total_turns = turns_per_day * active_days
    in_cost = (total_turns * avg_input_tokens / 1_000_000) * in_per_m
    out_cost = (total_turns * avg_output_tokens / 1_000_000) * out_per_m
    return in_cost + out_cost


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare AI monthly subscriptions vs pay-as-you-go API costs.")
    parser.add_argument("--turns", type=int, default=35, help="Average chat/coding turns per active day")
    parser.add_argument("--days", type=int, default=22, help="Active days per month")
    parser.add_argument("--input-tokens", type=int, default=3000, help="Average input tokens per turn (incl. context)")
    parser.add_argument("--output-tokens", type=int, default=600, help="Average output tokens per turn")
    parser.add_argument("--rate", type=float, default=7.25, help="USD to CNY exchange rate")
    args = parser.parse_args()

    print(f"Profile: {args.turns} turns/day x {args.days} days/mo | "
          f"{args.input_tokens} in / {args.output_tokens} out tokens per turn\n")
    print(f"{'Plan':<26} {'Sub/mo':>10} {'API/mo':>10} {'API (CNY)':>12} {'Recommendation'}")
    print("-" * 78)
    for cfg in PLANS.values():
        api_usd = estimate_monthly_api_usd(
            args.turns, args.days, args.input_tokens, args.output_tokens, cfg["in_per_m"], cfg["out_per_m"]
        )
        api_cny = api_usd * args.rate
        rec = "Monthly Plan" if api_usd >= cfg["monthly_usd"] else "Pay-As-You-Go API"
        print(f"{cfg['label']:<26} ${cfg['monthly_usd']:>8.2f} ${api_usd:>8.2f}   ¥{api_cny:>8.2f}   {rec}")


if __name__ == "__main__":
    main()
