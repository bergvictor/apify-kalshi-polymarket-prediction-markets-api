# Kalshi & Polymarket Unified Prediction Markets API (n8n / MCP)

[![Watch 45s Live Demo on YouTube](https://img.youtube.com/vi/R-o-bjqZrkg/maxresdefault.jpg)](https://youtu.be/R-o-bjqZrkg)
> **Watch the live walkthrough:** [Kalshi + Polymarket Live Odds API in 2.3s (Spreads, Volume & Liquidity | n8n + MCP Demo)](https://youtu.be/R-o-bjqZrkg)

> **Try live Kalshi vs Polymarket odds free in your browser (zero signup):** https://vimplement-tools.pages.dev/prediction-markets/

Fast, **zero-proxy** live prediction-market data API combining **Kalshi** and **Polymarket** into one normalized schema for **quant/arbitrage bots, financial newsrooms, n8n odds-movement alerts, and Claude / Cursor MCP forecasting agents** — priced at **`$0.004` per market (`$4/1k`)**.

## Why teams use this Actor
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

## Quickstart: AI Agents (MCP) & n8n HTTP Node
- **Claude / Cursor MCP Server URL:** `https://mcp.apify.com/?actors=vimplement/kalshi-polymarket-prediction-markets-api`
- **n8n Synchronous Endpoint:** `POST https://api.apify.com/v2/acts/vimplement~kalshi-polymarket-prediction-markets-api/run-sync-get-dataset-items`

## Fair Pay-Per-Event Pricing
- **`$0.004` per normalized market** (`$4.00` per 1,000 markets — filtered-out markets are free)
- **`$0.001` Actor start fee**

## Official Global MCP Registry & Interactive Setup Hubs

Connect this Actor alongside all **20 Zero-Proxy Apify APIs** in seconds:

- **Official Global MCP Registry:** [`io.github.bergvictor/vimplement-mcp-toolkit`](https://registry.modelcontextprotocol.io/v0/servers?search=vimplement) — live listing in the official Model Context Protocol Registry.
- **Interactive MCP Config Generator:** [vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/) — 1-click copy configs for Claude Desktop, Cursor, VS Code, Windsurf, and n8n.
- **20 Free Importable n8n Workflows:** [vimplement-tools.pages.dev/n8n-templates/](https://vimplement-tools.pages.dev/n8n-templates/) — 1-click copy or download ready-to-import JSON templates (also on [GitHub](https://github.com/bergvictor/vimplement-mcp-toolkit)).
- **19 Free Live Browser Tools:** [vimplement-tools.pages.dev](https://vimplement-tools.pages.dev) — zero-signup browser checkers including our [Live Kalshi vs Polymarket Odds Viewer](https://vimplement-tools.pages.dev/prediction-markets/).
- **Done-For-You 48h Pipeline Setup (`$299` flat):** [Book a custom Slack / HubSpot / Clay / n8n setup](https://www.vimplement.com/en/book?need=weekly-workflow&service=aiAutomation) — live in 48 hours, fixed price, no retainers.

## More Fast Zero-Proxy APIs by vimplement (20 Total)
- [Podcast Host Email, RSS Feed & Episode Scraper](https://apify.com/vimplement/podcast-rss-host-email-episode-scraper) — Active podcast `<itunes:email>`, sponsor signals & transcripts (`$5/1k`).
- [AI Search (GEO) & llms.txt Readiness Auditor](https://apify.com/vimplement/ai-search-geo-llms-txt-readiness-auditor) — Audit `GPTBot`/`ClaudeBot`, `/llms.txt` & Schema (`$5/1k`).
- [Website Contact, Ad Pixel & Tech Stack Enricher](https://apify.com/vimplement/website-contact-pixel-tech-enricher) — B2B emails, phones, ad pixels & tech stack (`$5/1k`).
- [B2B Email Verifier: MX, SPF, DMARC & Provider Check](https://apify.com/vimplement/b2b-email-mx-smtp-deliverability-verifier) — Live DoH MX/SPF/DMARC & gateway detection (`$3/1k`).
- [Website & Docs to LLM Markdown RAG Crawler](https://apify.com/vimplement/website-to-llm-markdown-rag-crawler) — Clean `llms.txt` & sitemap RAG Markdown chunks (`$2/1k`).
- [PDF to Markdown & Text Extractor](https://apify.com/vimplement/document-to-markdown) — OCR + clean document RAG chunks (`$4/1k`).
- [Career Site & ATS Jobs Scraper API](https://apify.com/vimplement/career-site-jobs) — Direct ATS feeds across 19 platforms (`$2/1k`).
- [Browse all 20 Zero-Proxy Apify APIs](https://apify.com/vimplement) — Prediction markets, SEC Form 13F/4/D, Federal Register, USASpending, SAM.gov, OpenFDA, EU TED, ClinicalTrials, jobs & B2B lead gen.
