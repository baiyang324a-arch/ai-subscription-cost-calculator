# AI Subscription vs Pay-As-You-Go API Cost Calculator (2026)

A lightweight, zero-dependency Python CLI utility and pricing reference for developers deciding between flat monthly AI subscriptions (**ChatGPT Plus / Pro**, **Google AI Pro**, **Claude Pro**) and pay-as-you-go official API billing.

- 🌐 **Interactive Web Calculator (Free, No Login)**: [bywpt.cn/ai-subscription-or-api/](https://bywpt.cn/ai-subscription-or-api/)
- 📊 **2026 Official USD Pricing Reference**: [bywpt.cn/ai-subscription-prices/](https://bywpt.cn/ai-subscription-prices/)

## Quick Start

Requires Python 3.9+ (no external packages needed):

```bash
python calculator.py --turns 40 --days 22 --input-tokens 3500 --output-tokens 600 --rate 7.25
```

### Example Output

```text
Profile: 40 turns/day x 22 days/mo | 3500 in / 600 out tokens per turn

Plan                           Sub/mo     API/mo    API (CNY) Recommendation
------------------------------------------------------------------------------
ChatGPT Plus                 $  20.00   $  12.98     ¥  94.11 Pay-As-You-Go API
Google AI Pro (Gemini)       $  19.99   $   9.13     ¥  66.19 Pay-As-You-Go API
Claude Pro                   $  20.00   $  17.16     ¥ 124.41 Pay-As-You-Go API
```

With heavier multi-turn code/PDF context (`--input-tokens 12000 --turns 45`), equivalent API billing quickly exceeds `$40–$70/month`, where flat `$20/month` subscriptions save over 50%.

## 2026 Official Billing Boundaries

| Provider | Consumer Subscription | Official Monthly USD | Includes Developer API Credits? |
| :--- | :--- | :--- | :--- |
| **OpenAI** | ChatGPT Plus / Pro | $20 / $100–$500 | No (OpenAI Platform API bills separately) |
| **Google** | Google AI Pro / Ultra | $19.99 / $99.99+ | No (Google AI Studio / Vertex AI bills separately) |
| **Anthropic** | Claude Pro / Max | $20 / $100–$200 | No (Anthropic Console API bills separately) |

## 中文简介

面向开发者的轻量级开源测算脚本，用于对比 **ChatGPT Plus/Pro、Google AI Pro（Gemini）与 Claude Pro** 的固定月费与官方按量 API Token 成本临界点。可直接运行 `calculator.py`，或使用免登录的在线可视化计算器：[AI 订阅月卡 vs API 成本换算器](https://bywpt.cn/ai-subscription-or-api/)。

## License

MIT
