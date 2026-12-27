# vimplement-tools

Claude Code plugin wiring the zero-auth hosted **vimplement Remote MCP server** (`https://vimplement-tools.pages.dev/api/mcp`) and one Markdown skill (`skills/vimplement-tools/SKILL.md`).

- **15 free read-only dataset tools** with zero API keys, zero accounts, zero hooks, and zero local scripts:
  - SEC EDGAR: Form 4 insider trades, Form 8-K material events, Form 13F institutional holdings, Form D private placements
  - Security & Compliance: CISA KEV / NIST NVD CVE 2.0, US Treasury OFAC SDN sanctions & wallet screening
  - Public Procurement & Regulations: SAM.gov federal opportunities, EU TED v3 tenders, US Federal Register rules & executive orders
  - Healthcare & Pharma: OpenFDA drug shortages & Drugs@FDA approvals, OpenFDA 510(k) device clearances & recalls
  - Business & Market Signals: Norway Brønnøysundregistrene (`data.brreg.no`), public ATS job boards (Greenhouse/Lever/Ashby/SmartRecruiters), public Shopify `/products.json` storefronts, Kalshi & Polymarket live odds
- **Optional bulk queries (`x402_bulk_data_query`)**: Returns expanded `15–100` row payloads via HTTP 402 Base Mainnet USDC (`$0.005–$0.01/call`). Never invoked with payment headers without explicit user confirmation.

## Privacy & Data Flow

Tool call arguments are sent over HTTPS to `https://vimplement-tools.pages.dev/api/mcp`, which queries the corresponding public upstream APIs and returns normalized JSON. Privacy policy: <https://vimplement-tools.pages.dev/privacy/>.
