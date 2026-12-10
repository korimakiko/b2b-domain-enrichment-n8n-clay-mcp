# LeadPulse B2B — Domain Email, DNS/DMARC, 75+ Tech-Stack & Buying-Signal Integrations

[![Apify Store](https://img.shields.io/badge/Apify_Store-Live_Actor-00C853?style=for-the-badge&logo=apify)](https://apify.com/leadpulse-labs/leadpulse-b2b-enricher)
[![Google Workspace Marketplace](https://img.shields.io/badge/Google_Sheets™-Install_Add--on-4285F4?style=for-the-badge&logo=googlesheets)](https://workspace.google.com/marketplace/app/leadpulse_domain_email_finder_b2b_leads/606706511233)
[![MCP Ready](https://img.shields.io/badge/AI_Agents-Apify_MCP_Ready-6366F1?style=for-the-badge)](./mcp/claude-cursor-mcp-config.json)
[![n8n Workflows](https://img.shields.io/badge/n8n_3.0-3_Ready_Workflows-EA4B71?style=for-the-badge&logo=n8n)](./workflows/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)](./LICENSE)

Official plug-and-play **n8n workflows**, **Clay.com HTTP API recipes**, **MCP Server configs** (Claude Desktop / Cursor), and **zero-dependency Python & Node.js scripts** for **[LeadPulse B2B Enricher](https://apify.com/leadpulse-labs/leadpulse-b2b-enricher)**.

Turn any raw list of company domains (from Google Maps, Apollo exports, directories, or CSVs) into **ranked business emails, live DNS MX/SPF/DMARC security posture, 75+ tech-stack & ad-pixel detections, business archetype classification, and 1-sentence cold email icebreakers** in ~0.8 seconds per domain.

---

## Why Outbound Teams & Automation Builders Use This

| Feature | Legacy Headless Scrapers / Heavy APIs | LeadPulse B2B (`leadpulse-labs/leadpulse-b2b-enricher`) |
| :--- | :--- | :--- |
| **Cost per 1,000 Valid Domains** | `$60 – $150` (`$0.06–$0.15/row` in Clay) | **`$3.00 – $4.00`** (`$0.003` base + `$0.001` signals) |
| **Dead / Parked / Invalid Domains** | Often billed credits anyway | **`$0.00` (Never billed)** |
| **Free Monthly Tier** | Trial-locked | **1,200+ domains/mo free** via Apify `$5` monthly credit (+ 5 instant zero-login scans at [leadpulselabs.com](https://leadpulselabs.com/#live-demo)) |
| **Hidden SPA Contact Pages** | Misses JS navbars or burns Puppeteer RAM | Smart fallback probing (`/contact`, `/about`, `/pricing`, RFC 9116 `security.txt`) + Cloudflare `data-cfemail` hex decoding |
| **DNS & Subdomain Intelligence** | Rarely included | Live `MX`, `SPF`, and `_dmarc` (`reject`/`quarantine`/`none`/`missing`) with automatic corporate apex fallback (`uk.brand.com` -> `brand.com`) |
| **False-Positive Buying Signals** | Flags SaaS companies for "missing Shopify apps" | Classifies `ECOMMERCE_DTC` vs `B2B_SAAS_TECH` vs `LOCAL_OR_AGENCY_SERVICE` first |

---

## Quick Links in This Repository

- **[`workflows/n8n-ai-outbound-agent-leadpulse-storepulse.json`](./workflows/n8n-ai-outbound-agent-leadpulse-storepulse.json)** — Flagship 29-node **n8n 3.0 AI Outbound SDR Agent** combining LeadPulse B2B (`$3/1k`), StorePulse Shopify/WooCommerce Spy (`$2.50/1k`), OpenAI Tools Agent, Slack alerts, and Gmail drafts.
- **[`workflows/n8n-sync-batch-enrichment.json`](./workflows/n8n-sync-batch-enrichment.json)** — Drop-in 3-node synchronous n8n enrichment pipeline (ideal for Instantly, Smartlead, HubSpot, or Google Sheets).
- **[`workflows/n8n-domain-to-gmail-drafts.json`](./workflows/n8n-domain-to-gmail-drafts.json)** — Async polling n8n workflow for large batches (up to 250 domains/run) that auto-creates personalized Gmail outreach drafts.
- **[`recipes/CLAY-SETUP.md`](./recipes/CLAY-SETUP.md)** — Exact Clay.com `HTTP API` column configuration + copy-paste JSONPath output mappings (cut Clay credit spend by ~90%).
- **[`mcp/claude-cursor-mcp-config.json`](./mcp/claude-cursor-mcp-config.json)** — Connect LeadPulse B2B directly to **Claude Desktop**, **Cursor**, or **Windsurf** via `mcp.apify.com`.
- **[`examples/enrich_domains.py`](./examples/enrich_domains.py)** & **[`examples/enrich_domains.mjs`](./examples/enrich_domains.mjs)** — Zero-dependency CLI scripts (`domains.txt` -> `enriched-leads.csv`).
- **[`examples/sample-output.json`](./examples/sample-output.json)** — Full sample JSON output for `cal.com`, `allbirds.com`, and `linear.app`.

---

## Make.com, Zapier, LangChain & Large-Batch Webhooks

- **Make.com & Zapier:** Point an **HTTP (`POST`)** module to `https://api.apify.com/v2/acts/leadpulse-labs~leadpulse-b2b-enricher/run-sync-get-dataset-items?format=json&clean=true` with `Authorization: Bearer YOUR_APIFY_API_TOKEN` and `{"domains": ["{{domain}}"]}` to enrich CRM/form leads on the fly.
- **LangChain / LlamaIndex / Flowise:** Feed `aiMarkdownBrief` + `suggestedIcebreaker` directly into AI SDR agents, or connect via `https://mcp.apify.com/?actors=leadpulse-labs/leadpulse-b2b-enricher`.
- **Large Batches (500–2,000 Domains):** Attach an **Apify Webhook** (`ACTOR.RUN.SUCCEEDED`) in the Actor's **Integrations** tab to push completed datasets to n8n, Make, or your backend with zero polling.

---

## 30-Second cURL Test

Grab your free Apify API token at [console.apify.com/settings/integrations](https://console.apify.com/settings/integrations) (`$5/mo` free platform credit included) and run:

```bash
curl -sS -X POST \
  "https://api.apify.com/v2/acts/leadpulse-labs~leadpulse-b2b-enricher/run-sync-get-dataset-items?format=json&clean=true" \
  -H "Authorization: Bearer YOUR_APIFY_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "domains": ["cal.com", "allbirds.com", "linear.app"],
    "maxPagesPerDomain": 3,
    "includeDnsIntel": true,
    "includeBuyingSignals": true
  }'
```

---

## Sample Enriched Record (Abbreviated)

```json
{
  "domain": "allbirds.com",
  "companyName": "Allbirds",
  "businessArchetype": "ECOMMERCE_DTC",
  "leadTier": "HOT",
  "leadScore": 84,
  "bestEmail": "press@allbirds.com",
  "bestEmailPersona": "sales_partnerships",
  "bestEmailConfidence": "high",
  "emailProvider": "Google Workspace",
  "dmarcPolicy": "reject",
  "spfConfigured": true,
  "techCount": 9,
  "technologies": [
    "Shopify",
    "Klaviyo",
    "Google Tag Manager",
    "Google Analytics 4",
    "Meta Pixel",
    "TikTok Pixel",
    "Yotpo",
    "Attentive",
    "Stripe"
  ],
  "buyingSignals": [
    {
      "code": "ACTIVE_MULTI_CHANNEL_PAID_ADS",
      "severity": "high",
      "headline": "Active multi-channel ad pixels detected (Meta + TikTok)"
    }
  ],
  "suggestedIcebreaker": "Noticed Allbirds is scaling paid acquisition across Meta and TikTok on Shopify alongside Klaviyo and Attentive — quick question on how you're handling post-click landing page conversion this quarter."
}
```

---

## 75+ Detected Technologies & Pixels

- **E-Commerce & CMS:** Shopify, Shopify Plus, WooCommerce, WordPress, Webflow, Framer, Wix, Squarespace, BigCommerce, Magento, Ghost, Sanity, Contentful
- **Paid Ads & Analytics:** Google Tag Manager (`GTM-`), GA4 (`G-`), Google Ads (`AW-`), Meta Pixel, TikTok Pixel, LinkedIn Insight Tag, X Pixel, Reddit Pixel, Pinterest Tag, Microsoft Clarity, Hotjar, PostHog, Segment, Mixpanel, Amplitude, Plausible, Fathom
- **CRM, Lifecycle & Support:** HubSpot, Pardot, Klaviyo, Mailchimp, ActiveCampaign, Omnisend, Attentive, Postscript, Intercom, Crisp, Drift, Zendesk, Gorgias, HelpScout, Plain
- **Reviews, Subscriptions, Booking & Billing:** Judge.me, Yotpo, Loox, Okendo, Stamped, Trustpilot, ReCharge, Stripe, Paddle, Calendly, Cal.com, Chili Piper, Greenhouse, Ashby, Lever
- **Email & DNS Security:** Google Workspace, Microsoft 365, Zoho Mail, Proton Mail, Fastmail, Mimecast, Proofpoint, Cloudflare Email Routing, SPF, DMARC (`reject` / `quarantine` / `none` / `missing`)

---

## Responsible Public Data Compliance

LeadPulse B2B inspects publicly accessible company webpages, RFC 9116 `/.well-known/security.txt`, and public DNS (`MX`/`TXT`) records only. It respects polite rate limits and never bypasses authentication walls, CAPTCHAs, or anti-bot gates.

- **Try Live on Apify Store:** [https://apify.com/leadpulse-labs/leadpulse-b2b-enricher](https://apify.com/leadpulse-labs/leadpulse-b2b-enricher)
