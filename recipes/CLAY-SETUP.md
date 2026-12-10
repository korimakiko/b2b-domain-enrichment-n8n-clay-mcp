# Clay.com HTTP API Enrichment Recipe (Save ~90% on Clay Credits)

Instead of spending **2–5 Clay credits (`$0.06–$0.15`) per row** to check a prospect's email infrastructure, DMARC policy, tech stack, and ad pixels, call **[LeadPulse B2B](https://apify.com/leadpulse-labs/leadpulse-b2b-enricher)** directly from a Clay **`HTTP API`** column for **`$0.003–$0.004` per valid domain** (`$3/1k` base, `$0` for dead/invalid domains, `1,200+` domains/month free via Apify's `$5` starter credit).

---

## Step 1: Add an `HTTP API` Column in Clay

1. Open your Clay table containing a company domain column (e.g., `/Domain`).
2. Click **Add Column** -> **Add Enrichment** -> search **`HTTP API`**.
3. Configure the request exactly as below:

- **Method:** `POST`
- **Endpoint:**
  ```text
  https://api.apify.com/v2/acts/leadpulse-labs~leadpulse-b2b-enricher/run-sync-get-dataset-items?format=json&clean=true
  ```
- **Headers:**
  - `Authorization`: `Bearer YOUR_APIFY_API_TOKEN`
  - `Content-Type`: `application/json`
- **Body:**
  ```json
  {
    "domains": ["{{Domain}}"],
    "maxPagesPerDomain": 3,
    "includeDnsIntel": true,
    "includeBuyingSignals": true
  }
  ```
  *(Replace `{{Domain}}` using Clay's `/` column token picker so it references your domain column cleanly.)*

4. **(Recommended) Conditional Run Formula:** Only run when `{{Domain}}` is not empty.

---

## Step 2: Map Output Fields into Clay Columns (1 Click)

After running 1 test row, click into the HTTP response cell and click **Add as column** on any of these fields:

| Clay Column Name | JSONPath / Response Path | Example Value |
| :--- | :--- | :--- |
| **Best Email** | `[0].bestEmail` | `sales@acme.io` |
| **Email Confidence** | `[0].bestEmailConfidence` | `high` |
| **Business Archetype** | `[0].businessArchetype` | `ECOMMERCE_DTC` / `B2B_SAAS_TECH` |
| **Lead Tier** | `[0].leadTier` | `HOT` / `WARM` / `COLD` |
| **Lead Score** | `[0].leadScore` | `82` |
| **Email Provider (MX)** | `[0].emailProvider` | `Google Workspace` / `Microsoft 365` |
| **DMARC Policy** | `[0].dmarcPolicy` | `reject` / `quarantine` / `none` / `missing` |
| **Tech Stack** | `[0].technologies` | `Shopify, Klaviyo, Meta Pixel, GA4` |
| **Cold Email Icebreaker** | `[0].suggestedIcebreaker` | `Noticed Acme runs Google Ads without a Meta Pixel...` |
| **Primary Pitch Angle** | `[0].primaryPitchAngle` | `Paid social retargeting gap on active paid-search traffic` |

---

## High-Reply Segmentation Ideas in Clay

1. **MSP / IT / Deliverability Agencies:** Filter `[0].emailProvider` in `("Google Workspace", "Microsoft 365")` AND `[0].dmarcPolicy` in `("none", "missing")`.
2. **Shopify / Retention Agencies:** Filter `[0].businessArchetype == "ECOMMERCE_DTC"` AND `[0].technologies` contains `"Shopify"` AND does not contain `"Klaviyo"`.
3. **Paid Media Agencies:** Filter `[0].buyingSignals[0].code` contains `"PIXEL"` or `"ADS"`.
