# Kalshi & Polymarket Unified Prediction Markets API (n8n / MCP)

[![Watch 45s Live Demo on YouTube](https://img.youtube.com/vi/R-o-bjqZrkg/maxresdefault.jpg)](https://youtu.be/R-o-bjqZrkg)
> **Watch the live walkthrough:** [Kalshi + Polymarket Live Odds API in 2.3s (Spreads, Volume & Liquidity | n8n + MCP Demo)](https://youtu.be/R-o-bjqZrkg)

Fast, **zero-proxy** live prediction-market data API combining **Kalshi** and **Polymarket** into one normalized schema for **quant/arbitrage bots, financial newsrooms, n8n odds-movement alerts, and Claude / Cursor MCP forecasting agents** — priced at **`$2.50 / 1,000` markets** (`$0.0025/market` on Free; down to **`$1.50 / 1,000`** on Gold — up to 40% off, `$0.00005` start, `$0/mo` minimum).

> **Try free & compare before you automate:**
> - **Free Live Browser Checker (zero signup):** [Live Kalshi vs Polymarket Odds Comparator](https://vimplement-tools.pages.dev/prediction-markets/)
> - **Zero-Auth Remote MCP & x402 USDC:** [15-Tool Remote MCP (`0` API keys)](https://vimplement-tools.pages.dev/mcp-server/) · [x402 Base Mainnet USDC API (`$0.005/call`)](https://vimplement-tools.pages.dev/x402/) · [OpenAPI Spec](https://vimplement-tools.pages.dev/api/x402/openapi.json)
> - **Technical Guide & API Benchmarks:** [Kalshi vs Polymarket Arbitrage & Spread Scanner Guide (Python)](https://vimplement-tools.pages.dev/guides/kalshi-polymarket-arbitrage-api-python/) · [SEC EDGAR & Market Intelligence Suite](https://vimplement-tools.pages.dev/sec-edgar-api-alternative/) · [Compliance & RegTech API Suite](https://vimplement-tools.pages.dev/compliance-sanctions-regtech-api/)
> - **Ecosystem & Done-For-You Builds:** [22 Free Tools](https://vimplement-tools.pages.dev) · [22 MIT n8n Workflows](https://vimplement-tools.pages.dev/n8n-templates/) · [22 Live APIs](https://apify.com/vimplement) · [Done-For-You 48h Automation Packages (`$499–$1,499`)](https://vimplement-tools.pages.dev/automation-packages/)

## Why Use This API vs `$200–$1,000/mo` Market Data Feeds

| Feature | This Actor (`vimplement`) | Paid Market Data Terminals | DIY Dual-Exchange Scripts |
| --- | --- | --- | --- |
| **Pricing** | **`$2.50 / 1,000` markets** (`$0.0025/market`; Gold **`$1.50/1k`**, `$0.00005` start, `$0/mo`) | `$200 - $1,000+/mo` seat/API tier | Engineering & hosting time |
| **Exchanges Covered** | **Kalshi Trade API + Polymarket Gamma API** | Single-venue or custom add-on | Two incompatible API schemas |
| **Proxies / API Keys** | **None required** | Paid key & rate-limit tiers | Manual auth, pagination & retries |
| **Normalized Microstructure** | **`yesPrice`, `yesPct`, `yesBid`, `yesAsk`, `spreadCents`, `volume24hUsd`, `liquidityUsd`** | Varies by vendor | Manual price/tick normalization |
| **Pre-Billing Signal Filter** | **Keywords, categories, `minVolume24hUsd`, `minLiquidityUsd` (filtered-out = free)** | Pay for full firehose | Pull & discard noisy markets |
| **MCP + n8n Native** | **Yes** (Official MCP Registry + 1-click n8n workflows) | Custom REST | Custom HTTP |

## 10-Second Claude Code / Cursor MCP Setup

Add this to Claude Desktop, Claude Code, Cursor, VS Code, or Windsurf (or generate multi-Actor configs at **[vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/)**):

```json
{
  "mcpServers": {
    "kalshi-polymarket": {
      "type": "http",
      "url": "https://mcp.apify.com/?actors=vimplement/kalshi-polymarket-prediction-markets-api",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

- **n8n Synchronous Endpoint:** `POST https://api.apify.com/v2/acts/vimplement~kalshi-polymarket-prediction-markets-api/run-sync-get-dataset-items`
- **Zero-Auth Remote MCP (`0` API keys):** Prefer instant access without an Apify token? Connect directly to [`https://vimplement-tools.pages.dev/api/mcp`](https://vimplement-tools.pages.dev/api/mcp) (`prediction_markets_odds` + 14 other live tools).

## Zero-Friction Access: Remote MCP, x402 USDC & Done-For-You Automation

Pick the integration layer that fits your workflow — from zero-auth agent previews to production pipelines:

- **Glama-Healthy Zero-Auth Remote MCP (`15` live tools, `0` API keys):** Connect Claude Desktop, Claude Code, Cursor, VS Code, or Windsurf straight to **[`https://vimplement-tools.pages.dev/api/mcp`](https://vimplement-tools.pages.dev/api/mcp)** (Streamable HTTP) to call **`prediction_markets_odds`** alongside 14 live financial, regulatory, and e-commerce tools with zero signup. Generate ready-to-paste client configs at **[vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/)**.
- **`x402` Base Mainnet USDC Pay-Per-Call (`$0.005–$0.01`, zero signup):** Autonomous AI agents and scripts can hit **[`/api/x402/markets`](https://vimplement-tools.pages.dev/api/x402/markets)** directly for **`$0.005` USDC/call** (up to 60 live normalized Kalshi & Polymarket records per call — zero accounts, zero API keys). Browse all 15 x402 routes at **[vimplement-tools.pages.dev/x402/](https://vimplement-tools.pages.dev/x402/)** or load the machine-readable **[x402 OpenAPI spec](https://vimplement-tools.pages.dev/api/x402/openapi.json)**.
- **Done-For-You 48-Hour n8n / Slack / CRM Automation Packages (`$499–$1,499`):** Want a production Kalshi/Polymarket spread scanner or odds-movement alert pipeline wired into n8n, Slack, Telegram, or your CRM with `onlyNew` deduplication and error alerts shipped in 48 hours? View fixed-price builds at **[vimplement-tools.pages.dev/automation-packages/](https://vimplement-tools.pages.dev/automation-packages/)** (`$0` retainer, full workflow ownership).

## Why Teams Use This Actor
- **Two Exchanges, One Normalized Schema** — Queries Kalshi's official Trade API (`api.elections.kalshi.com`) and Polymarket's official Gamma API (`gamma-api.polymarket.com`) concurrently over pure async HTTP with zero headless browsers and zero proxy burn.
- **Trading-Ready Probability & Microstructure Fields** — Outputs implied `yesPrice`, `noPrice`, `yesPct` (`0–100`), `yesBid`, `yesAsk`, `spreadCents`, `volume24hUsd`, `totalVolumeUsd`, `liquidityUsd`, `openInterest`, `closeTime`, and direct `url`.
- **Smart Signal Filtering Before You Pay** — Filter by `keywords` (e.g. `["fed", "ai", "bitcoin"]`), `categories`, `minVolume24hUsd`, and `minLiquidityUsd` so illiquid noise is excluded before billing.

## Example Input
```json
{
  "exchanges": ["kalshi", "polymarket"],
  "keywords": ["fed", "ai", "bitcoin"],
  "minVolume24hUsd": 1000,
  "maxMarketsPerExchange": 25,
  "sortBy": "volume24h"
}
```

## Example Output Item
```json
{
  "exchange": "polymarket",
  "marketId": "559651",
  "eventTicker": "ev1",
  "title": "Will Bitcoin reach $150k before 2027?",
  "subtitle": null,
  "category": "Crypto",
  "yesPrice": 0.38,
  "noPrice": 0.62,
  "yesPct": 38.0,
  "yesBid": 0.37,
  "yesAsk": 0.39,
  "spreadCents": 2.0,
  "volume24hUsd": 452100.25,
  "totalVolumeUsd": 8900000.0,
  "liquidityUsd": 612000.0,
  "openInterest": null,
  "closeTime": "2027-01-01T00:00:00Z",
  "url": "https://polymarket.com/event/btc-price-2027"
}
```

## Fair Pay-Per-Event Pricing
- **Actor start (`apify-actor-start`):** `$0.00005` per run (per GB memory, min 1 event)
- **Per normalized market (`market-extracted`):** filtered-out markets are free, with automatic Apify tier discounts up to **40% off**

| Apify Plan Tier | Per Market (`market-extracted`) | Per 1,000 Markets | Volume Discount |
| --- | --- | --- | --- |
| **FREE** | `$0.0025` | **`$2.50`** | Standard |
| **BRONZE** | `$0.0021` | **`$2.10`** | 16% off |
| **SILVER** | `$0.00175` | **`$1.75`** | 30% off |
| **GOLD / PLATINUM / DIAMOND** | `$0.0015` | **`$1.50`** | **40% off** |

> **Cost example:** Pulling `1,000` live normalized Kalshi & Polymarket markets costs **`$2.50`** on Free (or **`$1.50`** on Gold) + `$0.00005` start — vs `$200–$1,000+/mo` market data feeds.

## Official Global MCP Registry & Interactive Setup Hubs

Connect this Actor alongside all **22 Live APIs** in seconds:

- **Official Global MCP Registry (`v1.22.0`):** [`io.github.bergvictor/vimplement-mcp-toolkit`](https://registry.modelcontextprotocol.io/v0/servers?search=vimplement) — live listing in the official Model Context Protocol Registry.
- **Interactive MCP Config Generator:** [vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/) — 1-click copy configs for Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, and n8n.
- **22 Free MIT n8n Workflows:** [vimplement-tools.pages.dev/n8n-templates/](https://vimplement-tools.pages.dev/n8n-templates/) — 1-click copy or download ready-to-import JSON templates (also on [GitHub](https://github.com/bergvictor/vimplement-mcp-toolkit)).
- **Python Technical Guide:** [Kalshi vs Polymarket Arbitrage & Spread Scanner Guide (Python 3.10+)](https://vimplement-tools.pages.dev/guides/kalshi-polymarket-arbitrage-api-python/) — cross-venue matching, spread math, and automated odds alerts.
- **22 Free Live Browser Tools:** [vimplement-tools.pages.dev](https://vimplement-tools.pages.dev) — zero-signup browser checkers including our [Live Kalshi vs Polymarket Odds Viewer](https://vimplement-tools.pages.dev/prediction-markets/).
- **Done-For-You 48h Automation Packages (`$499–$1,499`):** [Fixed-price n8n, Slack & CRM automation builds](https://vimplement-tools.pages.dev/automation-packages/) — delivered async in 48 hours to 4 days with `onlyNew` dedup, error alerts, and full ownership (`$0` retainer).

## More Fast Zero-Proxy APIs by vimplement (22 Live APIs)
- [SEC Form 4 Insider Buying & Selling API](https://apify.com/vimplement/sec-form-4-insider-trading-api) — Real-time CEO/CFO buys & sells, USD values & 10b5-1 flags (`$3.50/1k`).
- [SEC Form 8-K Material Events, M&A & Cyber Breaches API](https://apify.com/vimplement/sec-form-8k-material-events-api) — Real-time Item 1.05 cyber breaches, CEO departures & M&A deals (`$3/1k`).
- [CISA KEV & NIST NVD CVE 2.0 Threat Intelligence API](https://apify.com/vimplement/cisa-kev-nvd-cve-vulnerabilities-api) — Actively exploited zero-days, ransomware flags & KEV cross-enrichment (`$2/1k`).
- [Shopify Store Product, Price, Discount & Stock Scraper](https://apify.com/vimplement/shopify-store-product-catalog-monitor) — Live Shopify prices, discount %, SKUs & stockouts (`$1/1k`).
- [Podcast Host Email, RSS Feed & Episode Scraper](https://apify.com/vimplement/podcast-rss-host-email-episode-scraper) — Active podcast `<itunes:email>`, sponsor signals & transcripts (`$2/1k`).
- [AI Search (GEO) & llms.txt Readiness Auditor](https://apify.com/vimplement/ai-search-geo-llms-txt-readiness-auditor) — Audit `GPTBot`/`ClaudeBot`, `/llms.txt` & Schema (`$2/1k`).
- [Website Contact, Ad Pixel & Tech Stack Enricher](https://apify.com/vimplement/website-contact-pixel-tech-enricher) — B2B emails, phones, ad pixels & tech stack (`$2/1k`).
- [B2B Email Verifier: MX, SPF, DMARC & Provider Check](https://apify.com/vimplement/b2b-email-mx-smtp-deliverability-verifier) — Live DoH MX/SPF/DMARC & gateway detection (`$1.50/1k`).
- [Website & Docs to LLM Markdown RAG Crawler](https://apify.com/vimplement/website-to-llm-markdown-rag-crawler) — Clean `llms.txt` & sitemap RAG Markdown chunks (`$2/1k`).
- [Browse all 22 Live Zero-Proxy Apify APIs](https://apify.com/vimplement) — Prediction markets, SEC Form 8-K/13F/4/D, CISA KEV/NVD CVE, Federal Register, USASpending, SAM.gov, OpenFDA, EU TED, ClinicalTrials, jobs & B2B lead gen (`$1–$4/1k`).
