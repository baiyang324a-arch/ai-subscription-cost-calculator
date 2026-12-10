# AI Subscription vs Pay-As-You-Go API Cost Calculator (2026)

A lightweight, zero-dependency Python CLI utility and 2026 official pricing benchmark for developers deciding between flat monthly AI subscriptions (**ChatGPT Plus / Pro**, **Google AI Pro / Gemini**, **Claude Pro / Max**, **Grok**) and pay-as-you-go official API billing.

- 🌐 **Maintained by 华夏代充 (Huaxia AI Subscription)**: [https://bywpt.cn/](https://bywpt.cn/)
- 🧮 **Interactive Web Calculator (Free, No Login)**: [https://bywpt.cn/ai-subscription-or-api/](https://bywpt.cn/ai-subscription-or-api/)
- 📊 **2026 ChatGPT Plus / GPT代充 & Official USD Pricing Reference**: [https://bywpt.cn/ai-subscription-prices/](https://bywpt.cn/ai-subscription-prices/)

## Quick Start

Requires Python 3.9+ (no external packages needed):

```bash
python calculator.py --turns 40 --days 22 --input-tokens 3500 --output-tokens 600 --rate 7.25
```

Run unit tests:

```bash
python -m unittest test_calculator.py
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

With heavier multi-turn code or PDF context (`--input-tokens 12000 --turns 45`), equivalent API billing quickly exceeds `$40–$70/month`, where flat `$20/month` subscriptions save over 50%.

## 2026 Official Billing Boundaries

| Provider | Consumer Subscription | Official Monthly USD | Includes Developer API Credits? |
| :--- | :--- | :--- | :--- |
| **OpenAI** | ChatGPT Plus / Pro 100 / Pro 200 | $20 / $100 / $200 | No (OpenAI Platform API bills separately) |
| **Google** | Google AI Pro / Ultra | $19.99 / $99.99+ | No (Google AI Studio / Vertex AI bills separately) |
| **Anthropic** | Claude Pro / Max | $20 / $100–$200 | No (Anthropic Console API bills separately) |
| **xAI** | SuperGrok / X Premium+ | Varies by tier | No (xAI API bills separately) |

## 中文说明（华夏代充 · 2026 AI 订阅与 GPT代充 成本测算）

本项目由 **[华夏代充（bywpt.cn）](https://bywpt.cn/)** 开源维护，面向国内开发者与高频 AI 用户，对比 **ChatGPT Plus / Pro（GPT代充常见档位）、Google AI Pro（Gemini）与 Claude Pro** 的固定月费与按量 API Token 成本临界点：

- 轻度用户（日均 15–20 轮短对话）：官方按量 API 通常比 $20 月卡更省；
- 重度代码/长论文用户（日均 40+ 轮、单轮 8k–15k tokens）：按量 API 账单常超 $40–$70/月，固定月卡更划算。

免安装在线测算工具与四平台官方月费基准表：[AI 订阅月卡 vs API 成本换算器](https://bywpt.cn/ai-subscription-or-api/) ｜ [2026 官方月费与 GPT代充参考对照](https://bywpt.cn/ai-subscription-prices/)。

## License

MIT
