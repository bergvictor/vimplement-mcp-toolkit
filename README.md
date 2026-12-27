# vimplement MCP & n8n Zero-Proxy Data Toolkit

[![Live Browser Tools](https://img.shields.io/badge/Live_Browser_Tools-22_Free_Checkers-0f766e)](https://vimplement-tools.pages.dev)
[![Technical Guides](https://img.shields.io/badge/Technical_Guides-22_Tutorials_%26_Calculators-0284c7)](https://vimplement-tools.pages.dev/guides/)
[![Standalone MCP Servers](https://img.shields.io/badge/Zero--Key_MIT_MCP-9_stdio_Servers-16a34a)](https://registry.modelcontextprotocol.io/v0/servers?search=bergvictor)
[![Apify Store](https://img.shields.io/badge/Apify_Store-22_Live_APIs_%241--%244%2F1k-0066ff)](https://apify.com/vimplement)
[![Official MCP Registry](https://img.shields.io/badge/Official_MCP_Registry-10%2F10_Active_v1.24.0-6d28d9)](https://registry.modelcontextprotocol.io/v0/servers?search=bergvictor)
[![Listed on mcpservers.org](https://mcpservers.org/badge.svg)](https://mcpservers.org/servers/bergvictor/vimplement-mcp-toolkit)
[![n8n Workflows](https://img.shields.io/badge/n8n-22_MIT_JSON_Templates-ea4b71)](./n8n_workflows)
[![License: MIT](https://img.shields.io/badge/License-MIT-334155)](./LICENSE)

Production **zero-proxy APIs, Model Context Protocol (MCP) servers, and MIT n8n workflows** built for **Claude Desktop**, **Cursor**, **VS Code**, **Windsurf**, **n8n**, **Make**, **Clay**, and autonomous agents — no monthly SaaS seats, no headless browser RAM burn, and failed domains/pages are never charged.

## Instant Hosted Cloud Access (Zero Local Setup)

Skip local installs — connect immediately over Streamable HTTP, pay per call in Base Mainnet USDC (`eip155:8453`) with zero API keys, or run bulk scheduled pipelines with Card/PayPal:

| Access Mode | Pricing & Billing | Direct Live Endpoints |
| --- | --- | --- |
| **Free Preview Remote MCP** | **`$0`** (zero auth, zero install) | [`vimplement-tools.pages.dev/api/mcp`](https://vimplement-tools.pages.dev/api/mcp) — `15` zero-auth tools + `x402_bulk_data_query` |
| **Pure Pay-Per-Call x402 MCP / REST** | **`$0.005–$0.01 / call`** (Base USDC, no API key) | [`vimplement-tools.pages.dev/api/x402/mcp`](https://vimplement-tools.pages.dev/api/x402/mcp) · [`vimplement-tools.pages.dev/x402/`](https://vimplement-tools.pages.dev/x402/) — **26/26 PaidByBots-verified** Base USDC endpoints (including verified `POST /api/x402/mcp`) |
| **Managed Bulk API on Apify Store** | **`$1–$4 / 1k`** (`$5/mo` free credit, Card/PayPal live) | [`apify.com/vimplement`](https://apify.com/vimplement) — all 22 live PPE Actors (`onlyNew` dedup, cron schedules, CSV/JSON & n8n) |

**Norway B2B EHF 3.0 & ELMA 2027 Compliance:** Run free bulk ELMA/Peppol lookups or grab the self-serve **`790 kr`** compliance kit (live checkout) at **[vimplement.no/ehf](https://www.vimplement.no/ehf)**.

> ### Start Here & Live Products (30 Seconds)
> - **Zero-Install Remote MCP & x402 Base USDC APIs (Zero Keys):** Connect over Streamable HTTP at [vimplement-tools.pages.dev/api/mcp](https://vimplement-tools.pages.dev/api/mcp) (`15` live tools, free preview) or pay `$0.005–$0.01` per bulk call in Base Mainnet USDC (`eip155:8453`) via [x402 Docs](https://vimplement-tools.pages.dev/x402/) · [OpenAPI 3.0.3 Spec](https://vimplement-tools.pages.dev/api/x402/openapi.json) · [Catalog JSON](https://vimplement-tools.pages.dev/api/x402/catalog) · [`/.well-known/x402`](https://vimplement-tools.pages.dev/.well-known/x402)
> - **22 Free Live Browser Tools** (zero signup): [vimplement-tools.pages.dev](https://vimplement-tools.pages.dev) · [All 22 Technical Guides](https://vimplement-tools.pages.dev/guides/) · [Interactive `llms.txt` & `robots.txt` Generator](https://vimplement-tools.pages.dev/guides/llms-txt-generator/)
> - **StoreWatch (Shopify Monitor):** [storewatch-app.pages.dev](https://storewatch-app.pages.dev) · [Chrome Extension](https://storewatch-app.pages.dev/chrome-extension/) — live multi-currency Shopify competitor price, discount & stockout monitor (2 stores free) + 1-click tab inspector
> - **Norway EHF 3.0 & ELMA 2027 Kit (`790 kr`):** [vimplement.no/ehf](https://www.vimplement.no/ehf) — free bulk ELMA/Peppol lookup + self-serve Fiken, Conta, Tripletex & PowerOffice kit for Norway's mandatory B2B EHF 3.0 law effective Jan 1, 2027
> - **9 Standalone Zero-Key MIT `stdio` MCP Servers** (see table below) + **10/10 active listings** on the [Official Global MCP Registry](https://registry.modelcontextprotocol.io/v0/servers?search=bergvictor)
> - **22 Hosted Apify PPE Actors (`$1–$4/1k`, `$0.00005` start, up to `40%` Gold volume discount, `$5/mo` free tier):** [apify.com/vimplement](https://apify.com/vimplement) · [MCP Config Generator](https://vimplement-tools.pages.dev/mcp-server/)
> - **22 MIT n8n Workflows:** [Browse & Copy Online](https://vimplement-tools.pages.dev/n8n-templates/) · [`./n8n_workflows`](./n8n_workflows)
> - **`$299` Done-For-You 48-Hour Setup (`$0` retainer):** [vimplement-tools.pages.dev/dfy-setup/](https://vimplement-tools.pages.dev/dfy-setup/)
> - *Paid-social or DTC marketer?* Turn existing product photos into 9x16 vertical test ads in 48h at [specads.pages.dev](https://specads.pages.dev).

## Free Local MCP vs Zero-Install Remote MCP & x402 vs Hosted Cloud vs `$299` Turnkey Setup

Start free locally in Claude or Cursor, connect zero-install over Streamable HTTP or pay per call in Base Mainnet USDC (`eip155:8453`) with zero API keys, or move to Apify cloud / a 48-hour turnkey pipeline for scheduled cron alerts, deduplication, and bulk exports:

| Capability | Free Local `stdio` MCP (9 MIT Repos) | Zero-Install Remote MCP & x402 (15 Live Endpoints) | Hosted Apify Cloud PPE (22 Live Actors) | `$299` Done-For-You 48h Setup |
|---|---|---|---|---|
| **Best For** | Interactive chat lookups in Claude Desktop / Cursor / Claude Code | Zero-install Streamable HTTP MCP previews & pay-per-call autonomous agents (no account or API key) | Recurring cron alerts, bulk CSV/JSON datasets, n8n/Make/Clay & full 22-Actor HTTP MCP | Teams wanting production Slack, Teams, PagerDuty, HubSpot, or n8n wired fast |
| **Pricing** | **`$0`** (MIT open source, zero keys) | **`$0` Remote MCP preview** · **`$0.005–$0.01 / call`** Base Mainnet USDC (`eip155:8453`) via x402 | **`$1–$4 / 1,000` records** (up to `40%` off on Apify Gold, `$0.00005` start, `$5/mo` free credit, `$0` idle, failed/filtered = `$0`) | **`$299` flat** (`$0` monthly retainer, 48h async delivery, no calls) |
| **Auth & Setup** | Local `uvx` / Python / Docker | **Zero API keys, zero accounts, zero local install** (`PAYMENT-REQUIRED` HTTP 402 header) | Apify personal API token (`console.apify.com`) | **Configured, filtered & live-tested end-to-end** |
| **Scheduled Cron + `onlyNew` Dedup** | Manual session only (no state store) | Stateless on-demand HTTP JSON (`15–100` items per paid x402 call) | **Built-in Apify Schedules + persistent `onlyNew` KV deduplication** | **Routed straight into Slack, Discord, PagerDuty, Sheets, CRM, or n8n** |
| **Rate-Limit & Upstream Handling** | Local IP; DIY retries on NVD/SEC/Shopify `429`/`503` | **Edge-hosted parsing & normalization on Cloudflare Pages** | **Managed retries/backoff, NVD 119-day clamping, XML parsing & KEV joins** | **Includes custom filter tuning + alert routing + handoff docs** |
| **Start Now** | [Pick a Free `stdio` Server ↓](#9-standalone-zero-key-mit-stdio-mcp-servers-1010-registry-active) | [x402 Docs & 15 Endpoints](https://vimplement-tools.pages.dev/x402/) · [OpenAPI 3.0.3](https://vimplement-tools.pages.dev/api/x402/openapi.json) | [Browse 22 Actors](https://apify.com/vimplement) · [Generate HTTP MCP Config](https://vimplement-tools.pages.dev/mcp-server/) | [Scope `$299` 48h Setup](https://vimplement-tools.pages.dev/dfy-setup/) |

### Zero-Install Remote MCP & x402 Base USDC Pay-Per-Call

Connect all 15 live hosted tools with zero local install and zero API keys over Streamable HTTP (`https://vimplement-tools.pages.dev/api/mcp`):

```bash
claude mcp add --transport http vimplement-live https://vimplement-tools.pages.dev/api/mcp
```

Or add the 1-line Streamable HTTP server entry to Cursor / Claude Desktop (`mcp.json`):

```json
{"mcpServers": {"vimplement-live": {"url": "https://vimplement-tools.pages.dev/api/mcp"}}}
```

**Using with DeepSeek Harness (DSH):** Add `https://vimplement-tools.pages.dev/api/mcp` as a remote MCP server (transport: `streamable-http`, authentication: none) in your DeepSeek Harness MCP configuration to expose all 15 read-only public-data tools (`cisa_kev_ransomware`, `ofac_sanctions_screen`, `sec_form8k_events`, `sam_gov_contracts`, etc.) plus the optional x402 Base USDC bulk endpoint (`x402_bulk_data_query`). No API keys or local install required.

For expanded bulk payloads (`15–100` items/call) without accounts or API keys, autonomous agents and x402 clients can call all 15 Base Mainnet USDC (`eip155:8453`) endpoints directly (discovery: [vimplement-tools.pages.dev/x402/](https://vimplement-tools.pages.dev/x402/) · [OpenAPI 3.0.3](https://vimplement-tools.pages.dev/api/x402/openapi.json) · [`/.well-known/x402`](https://vimplement-tools.pages.dev/.well-known/x402) · [`/api/x402/catalog`](https://vimplement-tools.pages.dev/api/x402/catalog)):

| Endpoint (`https://vimplement-tools.pages.dev/...`) | Base USDC Price | Paid Limit | MCP Tool Name |
|---|---:|---:|---|
| [`/api/x402/cve-kev`](https://vimplement-tools.pages.dev/api/x402/cve-kev) | `$0.005` | 100 | `cisa_kev_ransomware` |
| [`/api/x402/ofac`](https://vimplement-tools.pages.dev/api/x402/ofac) | `$0.005` | 100 | `ofac_sanctions_screen` |
| [`/api/x402/sec-insider`](https://vimplement-tools.pages.dev/api/x402/sec-insider) | `$0.01` | 75 | `sec_form4_insiders` |
| [`/api/x402/sec-8k`](https://vimplement-tools.pages.dev/api/x402/sec-8k) | `$0.01` | 75 | `sec_form8k_events` |
| [`/api/x402/sec-13f`](https://vimplement-tools.pages.dev/api/x402/sec-13f) | `$0.01` | 100 | `sec_form13f_holdings` |
| [`/api/x402/sec-form-d`](https://vimplement-tools.pages.dev/api/x402/sec-form-d) | `$0.01` | 15 | `sec_formd_startups` |
| [`/api/x402/sam`](https://vimplement-tools.pages.dev/api/x402/sam) | `$0.01` | 20 | `sam_gov_contracts` |
| [`/api/x402/ted`](https://vimplement-tools.pages.dev/api/x402/ted) | `$0.01` | 50 | `eu_ted_tenders` |
| [`/api/x402/federal-register`](https://vimplement-tools.pages.dev/api/x402/federal-register) | `$0.005` | 50 | `federal_register_search` |
| [`/api/x402/fda-shortages`](https://vimplement-tools.pages.dev/api/x402/fda-shortages) | `$0.005` | 50 | `openfda_drug_shortages` |
| [`/api/x402/fda-devices`](https://vimplement-tools.pages.dev/api/x402/fda-devices) | `$0.005` | 50 | `openfda_device_recalls` |
| [`/api/x402/brreg`](https://vimplement-tools.pages.dev/api/x402/brreg) | `$0.005` | 20 | `norway_brreg_companies` |
| [`/api/x402/jobs`](https://vimplement-tools.pages.dev/api/x402/jobs) | `$0.005` | 100 | `ats_career_jobs` |
| [`/api/x402/shopify`](https://vimplement-tools.pages.dev/api/x402/shopify) | `$0.01` | 100 | `shopify_store_catalog` |
| [`/api/x402/markets`](https://vimplement-tools.pages.dev/api/x402/markets) | `$0.005` | 60 | `prediction_markets_odds` |

## 9 Standalone Zero-Key MIT `stdio` MCP Servers (10/10 Registry Active)

All 9 run locally over `stdio` with zero API keys (plus this `vimplement-mcp-toolkit` HTTP suite = **10/10 active** on [registry.modelcontextprotocol.io](https://registry.modelcontextprotocol.io/v0/servers?search=bergvictor)):

| Server | Public Sources & Scope | GitHub Repo | Official Registry ID |
|---|---|---|---|
| **secops** | CISA KEV, NVD CVE 2.0, SEC 8-K 1.05, OFAC SDN/crypto | [secops-mcp-server](https://github.com/bergvictor/secops-mcp-server) | `io.github.bergvictor/secops-mcp-server` |
| **sec-edgar** | SEC Form 4 insider trades, 13F holdings, 8-K, Form D | [sec-edgar-mcp-server](https://github.com/bergvictor/sec-edgar-mcp-server) | `io.github.bergvictor/sec-edgar-mcp-server` |
| **govcon** | SAM.gov, USASpending awards, EU/NO TED, Federal Register | [govcon-mcp-server](https://github.com/bergvictor/govcon-mcp-server) | `io.github.bergvictor/govcon-mcp-server` |
| **biotech-fda** | ClinicalTrials.gov v2, OpenFDA shortages, 510(k) & recalls | [biotech-fda-mcp-server](https://github.com/bergvictor/biotech-fda-mcp-server) | `io.github.bergvictor/biotech-fda-mcp-server` |
| **ats-jobs** | Greenhouse, Lever, Ashby, SmartRecruiters & Recruitee | [ats-jobs-mcp-server](https://github.com/bergvictor/ats-jobs-mcp-server) | `io.github.bergvictor/ats-jobs-mcp-server` |
| **prediction-markets** | Live Kalshi & Polymarket odds, spreads, volume & liquidity | [prediction-markets-mcp-server](https://github.com/bergvictor/prediction-markets-mcp-server) | `io.github.bergvictor/prediction-markets-mcp-server` |
| **shopify-storefront** | Public Shopify product catalogs, prices, discounts & stock | [shopify-storefront-mcp-server](https://github.com/bergvictor/shopify-storefront-mcp-server) | `io.github.bergvictor/shopify-storefront-mcp-server` |
| **podcast-rss** | Apple Podcasts & RSS feeds, host emails, episodes & captions | [podcast-rss-mcp-server](https://github.com/bergvictor/podcast-rss-mcp-server) | `io.github.bergvictor/podcast-rss-mcp-server` |
| **ai-search-geo** | `robots.txt` crawler rules, `llms.txt`, sitemaps & Schema.org | [ai-search-geo-mcp-server](https://github.com/bergvictor/ai-search-geo-mcp-server) | `io.github.bergvictor/ai-search-geo-mcp-server` |

**Pricing Comparisons vs `$500–$2,000/mo` SaaS:** [SEC EDGAR](https://vimplement-tools.pages.dev/sec-edgar-api-alternative/) · [US & EU GovCon](https://vimplement-tools.pages.dev/govcon-tenders-api/) · [SecOps CISA/8-K](https://vimplement-tools.pages.dev/secops-cyber-threat-api/) · [Pharma & FDA](https://vimplement-tools.pages.dev/pharma-biotech-fda-api/) · [Compliance & OFAC](https://vimplement-tools.pages.dev/compliance-sanctions-regtech-api/)

---

## All 22 Hosted Actors (Pay-Per-Event via Apify / MCP — `$1–$4/1k`, Up to `40%` Off on Apify Gold)

Try 22 live zero-signup browser checkers first at **[vimplement-tools.pages.dev](https://vimplement-tools.pages.dev)**, then connect any or all 22 Actors via MCP, REST API, or n8n (`$0.00005` Actor start on 21/22 Actors, up to `40%` automatic volume discount on Apify Gold/Platinum/Diamond).

| Actor | What It Does | Speed | Pricing (PPE / Gold) | Try Free Live | Apify Store |
|---|---|---:|---:|---|---|
| **CISA KEV & NIST NVD CVE 2.0 Threat Intelligence API** | Official US CISA Known Exploited Vulnerabilities (`1,826+` zero-days) + NIST NVD CVE 2.0 parser with automatic CISA KEV cross-enrichment on every NVD CVE, confirmed ransomware campaign flags, CISA remediation due dates, CVSS v3.1/v4.0 scores, CWEs & `onlyNew` delta alerts (`source`, `query`, `cveId`, `ransomwareOnly`, `minSeverity`, `daysBack`, `onlyNew`, `maxRecords` — zero proxies, zero API key, vs `$500-$2,000+/mo` threat intel feeds) | ~1.5s | `$2 / 1k` (`$1.20`) | [Try Free](https://vimplement-tools.pages.dev/cve-kev-lookup/) | [Open Actor](https://apify.com/vimplement/cisa-kev-nvd-cve-vulnerabilities-api) |
| **SEC Form 8-K Material Events, M&A & Cyber Breaches API** | Official SEC EDGAR EFTS (`efts.sec.gov`) Form 8-K parser for Item 1.05 material cybersecurity incidents, Item 5.02 CEO/CFO departures, Item 1.01/2.01 M&A deals, Item 2.02 earnings, Item 1.03 bankruptcies & Item 4.02 restatements with clean tickers, normalized `eventCategories` & `onlyNew` delta alerts (`itemCodes`, `query`, `daysBack`, `includeAmendments`, `onlyNew`, `maxFilings` — zero proxies, zero API key, vs `$49-$299/mo` SEC-API.io / BamSEC) | ~1.8s | `$3 / 1k` (`$1.80`) | [Try Free](https://vimplement-tools.pages.dev/sec-8k-events/) | [Open Actor](https://apify.com/vimplement/sec-form-8k-material-events-api) |
| **OpenFDA Drug Shortages & NDC Approvals API** | Official `api.fda.gov` parser for active/resolved/discontinued US FDA Drug Shortages and Drugs@FDA NDA/ANDA/BLA approvals with package NDCs, availability flags, shortage reasons, dosage forms, manufacturer contacts, ISO `YYYY-MM-DD` dates & `onlyNew` daily alerts (`dataset`, `query`, `status`, `dosageForm`, `onlyNew`, `maxRecords` — zero proxies, zero API key, vs `$400-$2,000+/mo` Cortellis / Evaluate / hospital trackers) | ~1.5s | `$2.50 / 1k` (`$1.50`) | [Try Free](https://vimplement-tools.pages.dev/fda-drug-shortages/) | [Open Actor](https://apify.com/vimplement/openfda-drug-shortages-ndc-approvals-api) |
| **US Federal Register Rules & Executive Orders API** | Official `federalregister.gov/api/v1` parser for Presidential Executive Orders, Final Rules, Proposed Rules & Agency Notices with EO 12866 economically significant flags, normalized agencies (`SEC`, `FDA`, `FTC`, `EPA`, `DOD`), CFR citations, effective dates, comment deadlines & `onlyNew` daily alerts (`query`, `documentTypes`, `presidentialDocTypes`, `agencies`, `significantOnly`, `daysBack`, `onlyNew`, `maxDocuments` — zero proxies, zero API key, vs `$300-$1,500+/mo` Bloomberg Gov / FiscalNote / Regology) | ~1.5s | `$2.50 / 1k` (`$1.50`) | [Try Free](https://vimplement-tools.pages.dev/federal-register/) | [Open Actor](https://apify.com/vimplement/federal-register-rules-executive-orders-api) |
| **SEC Form 13F Hedge Fund Holdings API** | Official SEC EDGAR `13F-HR` XML parser for Berkshire Hathaway, Bridgewater, Scion, Pershing Square, Citadel & any 10-digit CIK returning consolidated exact USD position values, full-portfolio weight %, share counts, CUSIPs & `PUT`/`CALL` option flags (`managers`, `minPositionValueUsd`, `issuerFilter`, `includePutCall`, `sortBy`, `maxHoldingsPerManager`, `maxTotalHoldings` — zero proxies, zero API key, vs `$29-$300+/mo` WhaleWisdom / SEC-API.io / FMP) | ~2.0s | `$3 / 1k` (`$1.80`) | [Try Free](https://vimplement-tools.pages.dev/sec-13f-holdings/) | [Open Actor](https://apify.com/vimplement/sec-form-13f-hedge-fund-holdings-api) |
| **SEC Form 4 Insider Trading API** | Official SEC EDGAR Form 4 XML parser for C-Suite CEO/CFO & director open-market buys (`P`), sells (`S`), share counts, execution prices, total USD whale values & post-trade holdings (`tickers`, `transactionCodes`, `officersOnly`, `minTotalValueUsd`, `daysBack`, `onlyNew` daily alerts — zero proxies, zero API key, vs `$49-$299/mo` incumbents) | ~2.0s | `$3.50 / 1k` (`$2.10`) | [Try Free](https://vimplement-tools.pages.dev/sec-insider-trades/) | [Open Actor](https://apify.com/vimplement/sec-form-4-insider-trading-api) |
| **USASpending.gov Federal Contract Awards & Primes API** | Official U.S. Treasury USASpending.gov federal contract awards, grants & IDVs by keyword, NAICS code, prime contractor, agency & minimum $ value with exact award amounts, start/end recompete dates & direct award links (`awardCategory`, `keywords`, `naicsCodes`, `recipientName`, `agency`, `minAwardAmountUsd`, `daysBack`, `onlyNew` daily alerts — zero proxies, zero API key) | ~1.8s | `$3 / 1k` (`$1.80`) | [Try Free](https://vimplement-tools.pages.dev/usaspending-awards/) | [Open Actor](https://apify.com/vimplement/usaspending-federal-contract-awards-api) |
| **EU & Norway TED Public Procurement Tenders API** | Official EU & EEA TED v3 active public tenders across Norway, the Nordics & all EU countries by country, CPV code, keyword & notice type with buyer names, emails, deadlines & estimated values (`countries`, `cpvCodes`, `query`, `noticeTypes`, `daysBack`, `activeOnly`, `onlyNew` daily alerts — zero proxies, zero API key) | ~1.8s | `$3 / 1k` (`$1.80`) | [Try Free](https://vimplement-tools.pages.dev/eu-ted-tenders/) | [Open Actor](https://apify.com/vimplement/eu-ted-public-procurement-tenders-api) |
| **OpenFDA Medical Devices (510k) & Recalls API** | Official U.S. FDA openFDA 510(k) device clearances (with regulatory contact & panel) plus Class I/II/III device, drug & food recall enforcement reports (`datasets`, `query`, `classification`, `status`, `state`, `onlyNew` daily alerts — zero proxies, zero API key) | ~1.5s | `$2.50 / 1k` (`$1.50`) | [Try Free](https://vimplement-tools.pages.dev/fda-device-lookup/) | [Open Actor](https://apify.com/vimplement/openfda-medical-devices-recalls-api) |
| **ClinicalTrials.gov Recruiting Studies & Contacts API** | Official ClinicalTrials.gov v2 recruiting trials, phases, enrollment, industry sponsors, site counts & direct PI/coordinator emails & phones (`industrySponsorsOnly`, `requireContactEmail`, `onlyNew` daily alerts — zero proxies, zero API key) | ~2.0s | `$2.50 / 1k` (`$1.50`) | [Try Free](https://vimplement-tools.pages.dev/clinical-trials-finder/) | [Open Actor](https://apify.com/vimplement/clinicaltrials-gov-studies-contacts-api) |
| **SEC Form D Startup Funding & Executives Leads API** | Live official SEC EDGAR Form D private rounds, amount raised, offering size, Rule 506(b)/506(c), executives, signer title & issuer phone (`excludePooledFunds`, `onlyNew` daily alerts — 20x cheaper than `$80/1k` incumbents) | ~2.5s | `$4 / 1k` (`$2.40`) | [Try Free](https://vimplement-tools.pages.dev/sec-form-d-lookup/) | [Open Actor](https://apify.com/vimplement/sec-form-d-startup-funding-leads-api) |
| **SAM.gov US Federal Contracts & Contracting Officers API** | Official active US federal solicitations, NAICS & set-aside filters, response deadlines & contracting officer name, email & phone (`onlyNew` daily alerts) | ~2.5s | `$3 / 1k` (`$1.80`) | [Try Free](https://vimplement-tools.pages.dev/sam-gov-contracts/) | [Open Actor](https://apify.com/vimplement/sam-gov-federal-contracts-api) |
| **Kalshi & Polymarket Prediction Markets API** | Unified live YES/NO implied odds, spreads, 24h volume & liquidity across Kalshi and Polymarket | ~2.0s | `$2.50 / 1k` (`$1.50`) | [Try Free](https://vimplement-tools.pages.dev/prediction-markets/) | [Open Actor](https://apify.com/vimplement/kalshi-polymarket-prediction-markets-api) |
| **Podcast Host Email, RSS Feed & Episode Scraper** | Zero-proxy Apple Podcasts & RSS XML parser for `<itunes:email>`, active status (`<=60d`), hosting platform, sponsor signals, MP3 audio & `<podcast:transcript>` | ~2.5s | `$2 / 1k` (`$1.20`) | [Try Free](https://vimplement-tools.pages.dev/podcast-email-finder/) | [Open Actor](https://apify.com/vimplement/podcast-rss-host-email-episode-scraper) |
| **Website Contact, Ad Pixel & Tech Enricher** | Prioritized emails, phones, WhatsApp, booking links, pricing URL, 21+ ad pixels & tech stack | ~1.8s | `$2 / 1k` (`$1.20`) | [Live Hub](https://vimplement-tools.pages.dev) | [Open Actor](https://apify.com/vimplement/website-contact-pixel-tech-enricher) |
| **B2B Email MX, SPF, DMARC & Provider Verifier** | Live DNS-over-HTTPS MX/SPF/DMARC, typos, disposables, Nordic/EU role accounts & Google/M365/Proofpoint/Mimecast detection | ~0.8s | `$1.50 / 1k` (`$0.90`) | [Try Free](https://vimplement-tools.pages.dev/email-mx-checker/) | [Open Actor](https://apify.com/vimplement/b2b-email-mx-smtp-deliverability-verifier) |
| **AI Search (GEO) & `llms.txt` Readiness Auditor** | Audits `robots.txt` for 10 AI bots (`GPTBot`, `ClaudeBot`, `PerplexityBot`), `/llms.txt`, `sitemap.xml`, Schema.org & 0–100 GEO score | ~1.5s | `$2 / 1k` (`$1.20`) | [Try Free](https://vimplement-tools.pages.dev/ai-search-checker/) | [Open Actor](https://apify.com/vimplement/ai-search-geo-llms-txt-readiness-auditor) |
| **Website & Docs to LLM Markdown RAG Crawler** | Zero-browser `llms.txt` + `sitemap.xml` + BFS crawler outputting YAML Markdown & token-budgeted RAG chunks | ~2.1s | `$2 / 1k` (`$1.20`) | [Try Free](https://vimplement-tools.pages.dev/llm-markdown-converter/) | [Open Actor](https://apify.com/vimplement/website-to-llm-markdown-rag-crawler) |
| **Shopify Store Product, Price & Stock Scraper** | Storefront JSON catalog, live pricing, compare-at discount %, SKUs, variant availability & on-sale filter (hosted monitor: [StoreWatch](https://storewatch-app.pages.dev) · [Chrome Extension](https://storewatch-app.pages.dev/chrome-extension/)) | ~2.5s | `$1 / 1k` (`$0.60`) | [Try Free](https://vimplement-tools.pages.dev/shopify-inspector/) | [Open Actor](https://apify.com/vimplement/shopify-store-product-catalog-monitor) |
| **Norway Brreg B2B Company & CEO Registry** | Official `data.brreg.no` companies (SN2025 NACE, Oslo/municipality, new startups) + CEO (`Daglig leder`) & Board Chair from `/roller` (mandatory B2B EHF 3.0 effective Jan 1, 2027: free ELMA lookup + `790 kr` self-serve Fiken/Conta/Tripletex/PowerOffice kit at [vimplement.no/ehf](https://www.vimplement.no/ehf)) | ~3.0s | `$2.50 / 1k` (`$1.50`) | [Try Free](https://vimplement-tools.pages.dev/norway-brreg-lookup/) | [Open Actor](https://apify.com/vimplement/norway-brreg-company-lead-registry-scraper) |
| **PDF & Document to Markdown** | PDFs, scanned OCR pages, DOCX, PPTX, XLSX & HTML to clean Markdown tables & RAG chunks | ~4.6s | `$4 / 1k` (`$0.004/doc`) | [Live Hub](https://vimplement-tools.pages.dev) | [Open Actor](https://apify.com/vimplement/document-to-markdown) |
| **Career Site & ATS Jobs Scraper API** | Direct official ATS APIs across 19 platforms (Workday, Greenhouse, Lever, Ashby, Teamtailor, Jobylon & more) | ~4.0s | `$2 / 1k` | [Try Free](https://vimplement-tools.pages.dev/ats-job-checker/) | [Open Actor](https://apify.com/vimplement/career-site-jobs) |

---

## 10-Second MCP Setup (Claude Desktop / Cursor / VS Code / Windsurf)

Copy [`mcp/claude_desktop_config.json`](./mcp/claude_desktop_config.json) into your MCP client config and replace `YOUR_APIFY_TOKEN` with your Apify personal API token from `console.apify.com`, or generate a tailored single-tool or full-suite snippet at **[vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/)** (Official MCP Registry `v1.24.0` metadata in [`server.json`](./server.json) and [`glama.json`](./glama.json)):

```json
{
  "mcpServers": {
    "vimplement-data-tools": {
      "type": "http",
      "url": "https://mcp.apify.com/?actors=vimplement/cisa-kev-nvd-cve-vulnerabilities-api,vimplement/sec-form-8k-material-events-api,vimplement/openfda-drug-shortages-ndc-approvals-api,vimplement/federal-register-rules-executive-orders-api,vimplement/sec-form-13f-hedge-fund-holdings-api,vimplement/sec-form-4-insider-trading-api,vimplement/usaspending-federal-contract-awards-api,vimplement/eu-ted-public-procurement-tenders-api,vimplement/openfda-medical-devices-recalls-api,vimplement/clinicaltrials-gov-studies-contacts-api,vimplement/sec-form-d-startup-funding-leads-api,vimplement/sam-gov-federal-contracts-api,vimplement/kalshi-polymarket-prediction-markets-api,vimplement/podcast-rss-host-email-episode-scraper,vimplement/website-contact-pixel-tech-enricher,vimplement/b2b-email-mx-smtp-deliverability-verifier,vimplement/ai-search-geo-llms-txt-readiness-auditor,vimplement/website-to-llm-markdown-rag-crawler,vimplement/shopify-store-product-catalog-monitor,vimplement/norway-brreg-company-lead-registry-scraper,vimplement/document-to-markdown,vimplement/career-site-jobs",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

---

## Developer Quickstarts (Claude Code, OpenAI, LangChain, Python)

Copy-pasteable quickstarts in [`examples/`](./examples/) wired directly to our live pay-per-event Apify Actors and streamable-HTTP MCP endpoint:

- **Claude Code CLI (1-line MCP setup):** [`examples/claude_code_mcp.sh`](./examples/claude_code_mcp.sh) — Adds `document-to-markdown`, `career-site-jobs`, `sam-gov-federal-contracts-api`, `sec-form-8k-material-events-api`, and `cisa-kev-nvd-cve-vulnerabilities-api` via `claude mcp add --transport http`.
- **LangChain PDF & Docs RAG:** [`examples/langchain_pdf_rag.py`](./examples/langchain_pdf_rag.py) — Streams OCR Markdown + heading-aware chunks from `vimplement/document-to-markdown` and `vimplement/website-to-llm-markdown-rag-crawler` into `langchain_core.documents.Document` objects.
- **OpenAI Agents SDK (SEC + SecOps MCP):** [`examples/openai_agents_sec_secops.py`](./examples/openai_agents_sec_secops.py) — Connects `MCPServerStreamableHttp` to live SEC Form 8-K, SEC Form 4 insider buys, and CISA KEV ransomware feeds.
- **Zero-Dependency Python GovCon Pipeline:** [`examples/govcon_tender_pipeline.py`](./examples/govcon_tender_pipeline.py) — Pure `urllib` delta pipeline (`onlyNew: true`) combining US SAM.gov solicitations and EU/Norway TED v3 tenders.

Looking for compliance/sanctions API benchmarks or a turnkey production pipeline? See the **[Compliance & OFAC RegTech Suite](https://vimplement-tools.pages.dev/compliance-sanctions-regtech-api/)** or request a **[48h Done-For-You Setup (`$299` flat)](https://vimplement-tools.pages.dev/dfy-setup/)**.

---

## All 19 Technical Guides & Interactive Calculators (`vimplement-tools.pages.dev/guides/`)

Live-tested stdlib Python 3 tutorials, FastAPI webhooks, n8n alert recipes, MCP quickstarts, and interactive calculators (browse with category filters at **[vimplement-tools.pages.dev/guides/](https://vimplement-tools.pages.dev/guides/)**):

### Newest Guides (`#17–#19`)
- **#19 — [CISA KEV & NIST NVD CVE 2.0 Ransomware Alert Pipeline in Python & n8n (2026)](https://vimplement-tools.pages.dev/guides/cisa-kev-nvd-cve-ransomware-alert-pipeline-python-n8n/):** Joins official CISA KEV with NIST NVD CVE 2.0 CVSS scores, `onlyNew` JSON state dedup, Slack/Teams webhooks, n8n Workflow `#20`, `secops-mcp-server`, and [Actor #22 (`$2/1k`)](https://apify.com/vimplement/cisa-kev-nvd-cve-vulnerabilities-api).
- **#18 — [ATS Job Board Scraper in Python: Greenhouse, Lever & Ashby Public JSON APIs (2026)](https://vimplement-tools.pages.dev/guides/ats-job-board-scraper-greenhouse-lever-ashby-python/):** Stdlib Python 3 scraper across Greenhouse, Lever & Ashby public APIs with `--keyword` filters, `onlyNew` JSON dedup, CSV export, n8n Workflow `#07`, `ats-jobs-mcp-server`, and [Actor #1 (`$2/1k`, 19 ATS)](https://apify.com/vimplement/career-site-jobs).
- **#17 — [US Federal Register API Python Tutorial: Executive Orders, EO 12866 Rules & n8n Alerts (2026)](https://vimplement-tools.pages.dev/guides/federal-register-api-python-executive-orders-alerts/):** Zero-dependency Python 3 tracker for Presidential Executive Orders, EO 12866 significant rules, agency slugs, CFR refs & open comment deadlines with `onlyNew` dedup, n8n Workflow `#17`, `govcon-mcp-server`, and [Actor #19 (`$2.50/1k`)](https://apify.com/vimplement/federal-register-rules-executive-orders-api).

### Full Index (`#1–#16`)
| # | Guide / Interactive Tool | Category | Stack / Paired Product |
|---:|---|---|---|
| 16 | [Norway EHF 3.0 & ELMA 2027 Mandate Guide: Bulk Peppol Lookup & Accounting Migration](https://vimplement-tools.pages.dev/guides/norway-ehf-2027-elma-peppol-lookup-guide/) | B2B & Nordic | Python 3 · Free ELMA + [`790 kr` Kit](https://www.vimplement.no/ehf) |
| 15 | [AI Search (GEO) & `/llms.txt` Technical Audit Checklist (2026)](https://vimplement-tools.pages.dev/guides/ai-search-geo-llms-txt-audit-checklist-2026/) | RAG & GEO | Python 3 · n8n `#04` · Actor `#8` (`$2/1k`) |
| 14 | [Monitor Competitor Shopify Prices, Discounts & Stockouts in Python & n8n (2026)](https://vimplement-tools.pages.dev/guides/shopify-competitor-price-stock-monitor-python-n8n/) | E-Commerce | Python 3 · [StoreWatch](https://storewatch-app.pages.dev) · Actor `#4` (`$1/1k`) |
| 13 | [Connect Claude Code & Cursor to Live Data APIs via MCP](https://vimplement-tools.pages.dev/guides/claude-code-mcp-data-apis/) | RAG & MCP | Streamable HTTP MCP · 5 prompt examples |
| 12 | [Convert PDFs, DOCX & Websites to Clean LLM Markdown & RAG Chunks](https://vimplement-tools.pages.dev/guides/pdf-to-markdown-rag-pipeline-apify/) | RAG & MCP | Python · n8n · Actors `#2` (`$4/1k`) & `#5` (`$2/1k`) |
| 11 | [Extract Fresh SEC Form D Startup Funding Rounds & Founder Contacts (`$4/1k`)](https://vimplement-tools.pages.dev/guides/sec-form-d-startup-funding-leads-n8n/) | FinTech | n8n `#10` · cURL · Actor `#12` (`$4/1k`) |
| 10 | [SEC Form 4 Insider Buying & 13F Hedge Fund Tracker in Python, n8n, or Claude MCP](https://vimplement-tools.pages.dev/guides/sec-form-4-13f-insider-whale-tracker/) | FinTech | Python · n8n `#15/#16` · Actors `#17` (`$3.50/1k`) & `#18` (`$3/1k`) |
| 9 | [Automate SAM.gov US Federal Contracts & EU TED Public Tenders Into Slack or HubSpot](https://vimplement-tools.pages.dev/guides/sam-gov-eu-ted-tenders-n8n-alerts/) | GovCon | n8n `#09/#13/#14` · Actors `#11/#15/#16` (`$3/1k`) |
| 8 | [SAM.gov API Python Tutorial (2026) — Zero-Key Federal Contract Search](https://vimplement-tools.pages.dev/guides/sam-gov-api-python-tutorial/) | GovCon | Python 3.10+ · `govcon-mcp` · Actor `#11` (`$3/1k`) |
| 7 | [Automate SEC Form 8-K Item 1.05 Cyber Breaches & CISA KEV Ransomware Slack Alerts](https://vimplement-tools.pages.dev/guides/sec-8k-cisa-kev-slack-alerts/) | SecOps | n8n `#19/#20` · Slack & PagerDuty · Actors `#21/#22` |
| 6 | [SEC Form 8-K Item 1.05 Cybersecurity Breach Alert Webhook (Python + FastAPI + n8n)](https://vimplement-tools.pages.dev/guides/sec-form-8k-item-1-05-cyber-alert-webhook/) | SecOps | Python · FastAPI · `secops-mcp` · Actor `#21` (`$3/1k`) |
| 5 | [Norway Brreg API Python Tutorial — B2B Lead & CEO Enrichment](https://vimplement-tools.pages.dev/guides/norway-brreg-api-python-lead-enrichment/) | B2B & Nordic | Python 3.10+ · SN2025 NACE · Actor `#7` (`$2.50/1k`) |
| 4 | [Kalshi vs Polymarket Arbitrage & Spread Scanner API (Python 3.10+)](https://vimplement-tools.pages.dev/guides/kalshi-polymarket-arbitrage-api-python/) | FinTech | Python 3.10+ · `prediction-markets-mcp` · Actor `#10` (`$2.50/1k`) |
| 3 | [OFAC Sanctions & Crypto Wallet KYC Webhook (Python + FastAPI + n8n)](https://vimplement-tools.pages.dev/guides/ofac-sanctions-kyc-webhook/) | SecOps | Python · FastAPI · Free `/api/ofac` · n8n `#22` |
| 2 | [Free `/llms.txt` & `robots.txt` AI-Search Generator (`llmstxt.org` Spec)](https://vimplement-tools.pages.dev/guides/llms-txt-generator/) | Calculator | Client-side interactive generator |
| 1 | [Apify vs Firecrawl Pricing Calculator (2026) — PPE vs Monthly SaaS](https://vimplement-tools.pages.dev/guides/apify-vs-firecrawl-pricing-calculator/) | Calculator | Client-side cost & `$299` breakeven calculator |

---

## 22 Importable n8n Workflow Templates (`n8n_workflows/`)

Browse or copy online at **[vimplement-tools.pages.dev/n8n-templates/](https://vimplement-tools.pages.dev/n8n-templates/)**, or import any JSON file directly in n8n (**Workflows → Import from File**). Templates `01–20` use your Apify token (`YOUR_APIFY_TOKEN`), while `21` and `22` call live zero-auth public endpoints out of the box:

1. [`01_nordic_b2b_brreg_enrich_verify.json`](./n8n_workflows/01_nordic_b2b_brreg_enrich_verify.json) — Pulls Oslo software `AS` companies + CEOs from Brreg → enriches websites → verifies every email via DoH MX/SPF/DMARC (~`$0.12` per 20-company batch, verified in <10s).
2. [`02_shopify_price_drop_monitor.json`](./n8n_workflows/02_shopify_price_drop_monitor.json) — Daily schedule monitoring competing Shopify DTC stores for in-stock discounted items (`onSaleOnly: true`).
3. [`03_docs_llms_txt_rag_ingest.json`](./n8n_workflows/03_docs_llms_txt_rag_ingest.json) — Crawls any technical docs site via `/llms.txt` & `/sitemap.xml` into 500-token RAG chunks ready for Pinecone, Qdrant, or Supabase pgvector.
4. [`04_ai_search_geo_client_audit.json`](./n8n_workflows/04_ai_search_geo_client_audit.json) — Bulk AI Search (GEO) audit checking `GPTBot`/`ClaudeBot`/`PerplexityBot`, `/llms.txt`, and Schema.org across prospect domains.
5. [`05_podcast_sponsor_lead_outreach.json`](./n8n_workflows/05_podcast_sponsor_lead_outreach.json) — Discovers active podcasts with `<itunes:email>` host contacts → filters active shows → verifies every host email via live MX/SPF/DMARC before PR/sponsor outreach.
6. [`06_pdf_document_to_rag_chunks.json`](./n8n_workflows/06_pdf_document_to_rag_chunks.json) — Converts PDFs, scanned OCR pages, DOCX/PPTX/XLSX into 500-token RAG chunks ready for vector stores.
7. [`07_career_site_ats_job_monitor.json`](./n8n_workflows/07_career_site_ats_job_monitor.json) — Daily hiring-signal monitor across 19 ATS platforms with `onlyNewJobs: true`.
8. [`08_prediction_market_odds_alerts.json`](./n8n_workflows/08_prediction_market_odds_alerts.json) — Polls live Kalshi & Polymarket odds every 4 hours, filtering contested high-volume markets (15%–85% YES).
9. [`09_sam_gov_federal_contracts_alerts.json`](./n8n_workflows/09_sam_gov_federal_contracts_alerts.json) — Daily SAM.gov US federal bid monitor (`onlyNew: true`) extracting contracting officer name, email & phone with ready-to-enable Slack Webhook and Google Sheets outputs.
10. [`10_sec_form_d_startup_funding_alerts.json`](./n8n_workflows/10_sec_form_d_startup_funding_alerts.json) — Daily SEC EDGAR Form D private startup funding alert (`onlyNew: true`, `excludePooledFunds: true`, `minAmountSoldUsd: 500000`) extracting amount raised, executives, signer title & issuer phone with ready-to-enable Slack Webhook and Google Sheets outputs.
11. [`11_clinical_trials_biotech_alerts.json`](./n8n_workflows/11_clinical_trials_biotech_alerts.json) — Daily ClinicalTrials.gov recruiting biotech & pharma trial monitor (`onlyNew: true`, `industrySponsorsOnly: true`, `requireContactEmail: true`) extracting NCT ID, phase, enrollment, site count, PI name & direct researcher/coordinator email & phone with ready-to-enable Slack Webhook and Google Sheets outputs.
12. [`12_openfda_recalls_510k_alerts.json`](./n8n_workflows/12_openfda_recalls_510k_alerts.json) — Daily openFDA 510(k) medical device clearance & Class I/II/III device/drug recall monitor (`onlyNew: true`, `datasets: ["510k", "device_recalls", "drug_recalls"]`) extracting K-numbers, regulatory contacts, recalling firms, recall reasons & direct FDA links with ready-to-enable Slack Webhook and Google Sheets outputs.
13. [`13_eu_ted_public_tenders_alerts.json`](./n8n_workflows/13_eu_ted_public_tenders_alerts.json) — Daily EU & Norway TED v3 public procurement tender monitor (`onlyNew: true`, `countries: ["NOR", "SWE", "DNK"]`, `cpvCodes: ["72000000"]`) extracting publication number, title, buyer name, country, deadline, estimated value, CPV codes & buyer email with ready-to-enable Slack Webhook and Google Sheets outputs.
14. [`14_usaspending_recompete_alerts.json`](./n8n_workflows/14_usaspending_recompete_alerts.json) — Daily USASpending.gov federal contract awards & recompete alert (`onlyNew: true`, `naicsCodes: ["541511"]`, `minAwardAmountUsd: 1000000`) extracting prime contractor, exact `$` award amount, agency, start → end recompete date, description & direct USASpending link with ready-to-enable Slack Webhook and Google Sheets outputs.
15. [`15_sec_form_4_insider_buying_alerts.json`](./n8n_workflows/15_sec_form_4_insider_buying_alerts.json) — Daily SEC EDGAR Form 4 C-Suite insider buying alert (`onlyNew: true`, `transactionCodes: ["P"]`, `officersOnly: true`, `minTotalValueUsd: 50000`) extracting ticker, company, insider name & officer title, shares, execution price, total USD whale value, post-trade holdings & direct SEC filing URL with ready-to-enable Slack Webhook, Discord Webhook, Email, and Google Sheets outputs.
16. [`16_sec_form_13f_whale_holdings_tracker.json`](./n8n_workflows/16_sec_form_13f_whale_holdings_tracker.json) — Weekly SEC EDGAR Form 13F hedge fund whale holdings tracker (`managers`, `minPositionValueUsd: 10000000`, `maxHoldingsPerManager: 25`, `maxTotalHoldings: 100`) extracting manager, issuer, CUSIP, exact USD position value, full-portfolio weight %, `PUT`/`CALL` flags & direct SEC 13F filing URL with ready-to-enable Slack Webhook, Discord Webhook, Email, and Google Sheets outputs.
17. [`17_federal_register_rules_executive_orders_alerts.json`](./n8n_workflows/17_federal_register_rules_executive_orders_alerts.json) — Daily US Federal Register Rules & Executive Orders alert (`onlyNew: true`, `documentTypes: ["RULE", "PRORULE", "PRESDOCU"]`, `daysBack: 7`, optional `agencies`, `query`, `significantOnly`) extracting `documentNumber`, `title`, `type`, `executiveOrderNumber`, `agencies`, `significant`, `commentsCloseOn`, `cfrReferences` & `htmlUrl` with ready-to-enable Slack Webhook, Discord Webhook, Email, and Google Sheets outputs.
18. [`18_fda_drug_shortages_approvals_alerts.json`](./n8n_workflows/18_fda_drug_shortages_approvals_alerts.json) — Daily US FDA Drug Shortages & Drugs@FDA Approvals alert (`dataset: "shortages"`, `status: "Current"`, `onlyNew: true`, optional `query`, `dosageForm`, `maxRecords`) extracting `genericName`, `brandName`, `companyName`, `status`, `availability`, `shortageReason`, `dosageForm`, `packageNdc`, `applicationNumber`, `updateDate` & `sourceUrl` with ready-to-enable Slack Webhook, Discord Webhook, Email, and Google Sheets outputs.
19. [`19_sec_form_8k_cyber_ma_alerts.json`](./n8n_workflows/19_sec_form_8k_cyber_ma_alerts.json) — Daily SEC EDGAR Form 8-K Material Events alert (`itemCodes: ["1.05", "5.02", "1.01"]`, `onlyNew: true`, optional `query`, `daysBack`, `maxFilings`) tracking Item 1.05 cyber breaches, Item 5.02 CEO/C-Suite changes & Item 1.01/2.01 M&A agreements with category-based Slack Webhook routing (Cyber / High-Risk, CEO / C-Suite, M&A Deals, General 8-K) plus Discord Webhook, Email, and Google Sheets outputs.
20. [`20_cisa_kev_ransomware_cve_alerts.json`](./n8n_workflows/20_cisa_kev_ransomware_cve_alerts.json) — Daily CISA KEV Zero-Day & Ransomware CVE SecOps alert (`source: "kev"`, `onlyNew: true`, optional `query`, `ransomwareOnly`, `minSeverity`, `daysBack`, `maxRecords`) routing ransomware-confirmed KEVs to Urgent Slack, PagerDuty Events v2 & Urgent Email and standard CISA KEVs to SecOps Slack, while logging every alert to Google Sheets.
21. [`21_openalex_funded_research_alerts.json`](./n8n_workflows/21_openalex_funded_research_alerts.json) — Daily zero-auth OpenAlex funded research papers & grants alert calling `https://api.openalex.org/works` directly (`awards.id:!null`, optional `query`, `countryCode`, `daysBack`, `openAccessOnly`, `sortBy`, `maxWorks`), routing high-impact grant breakthroughs to Slack R&D alerts and logging paper metadata, funder award IDs, corresponding authors, DOIs & OA PDFs to Google Sheets.
22. [`22_ofac_sanctions_crypto_kyc_alerts.json`](./n8n_workflows/22_ofac_sanctions_crypto_kyc_alerts.json) — Daily zero-auth US Treasury OFAC SDN & crypto wallet monitor plus real-time Webhook KYC/AML name & wallet screening calling `https://vimplement-tools.pages.dev/api/ofac` directly (`q`, `program`, `crypto`, `limit`), routing exact wallet and high-risk sanctions hits to Slack Compliance Alerts and logging every verdict to Google Sheets.

## 22 Free Live Browser Checkers (`vimplement-tools.pages.dev`)
1. [US Treasury OFAC Sanctions (SDN) & Crypto Wallet Screening Checker](https://vimplement-tools.pages.dev/ofac-sanctions-checker/)
2. [URL to Clean LLM Markdown & 500-Token RAG Chunks Converter](https://vimplement-tools.pages.dev/llm-markdown-converter/)
3. [OpenAlex Research Papers, Grants & Corresponding Authors Lookup](https://vimplement-tools.pages.dev/research-grants-lookup/)
4. [CISA KEV & NIST NVD CVE Vulnerability Lookup](https://vimplement-tools.pages.dev/cve-kev-lookup/)
5. [SEC Form 8-K Material Events Lookup](https://vimplement-tools.pages.dev/sec-8k-events/)
6. [US FDA Drug Shortages & Drugs@FDA Approvals Lookup](https://vimplement-tools.pages.dev/fda-drug-shortages/)
7. [US Federal Register Rules & Executive Orders Lookup](https://vimplement-tools.pages.dev/federal-register/)
8. [SEC Form 13F Hedge Fund Holdings Lookup](https://vimplement-tools.pages.dev/sec-13f-holdings/)
9. [SEC Form 4 Insider Trading Lookup](https://vimplement-tools.pages.dev/sec-insider-trades/)
10. [USASpending.gov Federal Contract Awards & Primes](https://vimplement-tools.pages.dev/usaspending-awards/)
11. [EU & Norway TED Public Tenders Finder](https://vimplement-tools.pages.dev/eu-ted-tenders/)
12. [FDA 510(k) Clearances & Recall Lookup](https://vimplement-tools.pages.dev/fda-device-lookup/)
13. [ClinicalTrials.gov Recruiting Trials & PI Contacts](https://vimplement-tools.pages.dev/clinical-trials-finder/)
14. [SEC Form D Startup Funding & Founder Phone Finder](https://vimplement-tools.pages.dev/sec-form-d-lookup/)
15. [SAM.gov Federal Contracts & Contracting Officers](https://vimplement-tools.pages.dev/sam-gov-contracts/)
16. [Kalshi vs Polymarket Live Odds Comparator](https://vimplement-tools.pages.dev/prediction-markets/)
17. [Norway Brreg Company & CEO Lookup](https://vimplement-tools.pages.dev/norway-brreg-lookup/) · [Norway EHF 3.0 & ELMA 2027 Lookup + 790 kr Kit](https://www.vimplement.no/ehf)
18. [Shopify Product, Discount & Stock Inspector](https://vimplement-tools.pages.dev/shopify-inspector/) · [StoreWatch](https://storewatch-app.pages.dev) · [Chrome Extension](https://storewatch-app.pages.dev/chrome-extension/)
19. [B2B Email MX, SPF, DMARC & Gateway Checker](https://vimplement-tools.pages.dev/email-mx-checker/)
20. [Podcast Host Email & RSS Inspector](https://vimplement-tools.pages.dev/podcast-email-finder/)
21. [AI Search (GEO) & `/llms.txt` Checker](https://vimplement-tools.pages.dev/ai-search-checker/)
22. [Career Site & ATS Job Board Checker](https://vimplement-tools.pages.dev/ats-job-checker/)

## Individual Open-Source Repositories
- https://github.com/bergvictor/apify-cisa-kev-nvd-cve-vulnerabilities-api
- https://github.com/bergvictor/apify-sec-form-8k-material-events-api
- https://github.com/bergvictor/apify-openfda-drug-shortages-api
- https://github.com/bergvictor/apify-federal-register-rules-api
- https://github.com/bergvictor/apify-sec-form-13f-holdings
- https://github.com/bergvictor/apify-sec-form-4-insider-trading-api
- https://github.com/bergvictor/apify-usaspending-federal-contract-awards-api
- https://github.com/bergvictor/apify-eu-ted-public-procurement-tenders-api
- https://github.com/bergvictor/apify-openfda-medical-devices-recalls-api
- https://github.com/bergvictor/apify-clinicaltrials-gov-studies-contacts-api
- https://github.com/bergvictor/apify-sec-form-d-startup-funding-leads-api
- https://github.com/bergvictor/apify-sam-gov-federal-contracts-api
- https://github.com/bergvictor/apify-kalshi-polymarket-prediction-markets-api
- https://github.com/bergvictor/apify-podcast-rss-host-email-episode-scraper
- https://github.com/bergvictor/apify-website-contact-pixel-tech-enricher
- https://github.com/bergvictor/apify-b2b-email-mx-smtp-deliverability-verifier
- https://github.com/bergvictor/apify-ai-search-geo-llms-txt-readiness-auditor
- https://github.com/bergvictor/apify-website-to-llm-markdown-rag-crawler
- https://github.com/bergvictor/apify-shopify-store-product-catalog-monitor
- https://github.com/bergvictor/apify-norway-brreg-company-lead-registry-scraper
- https://github.com/bergvictor/apify-document-to-markdown
- https://github.com/bergvictor/apify-career-site-jobs

---

## Done-For-You Setup ($299 Flat, $0 Retainer, 48h)

Need these OFAC sanctions/crypto KYC, CISA KEV, SEC 8-K/13F/4/D, Federal Register, GovCon, EU TED, FDA, ClinicalTrials, or B2B data feeds wired into your Slack, Discord, PagerDuty, Google Sheets, CRM, or n8n instance? See **[vimplement-tools.pages.dev/dfy-setup/](https://vimplement-tools.pages.dev/dfy-setup/)** or email **victor.berg@vimplement.com** with the feeds and filters you want for a `$299` flat setup delivered in 48 hours.
