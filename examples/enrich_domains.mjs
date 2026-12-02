#!/usr/bin/env node
/**
 * Zero-dependency Node.js (18+) quickstart for LeadPulse B2B Domain Enricher.
 * Usage:
 *   APIFY_API_TOKEN=apify_api_... node enrich_domains.mjs cal.com allbirds.com linear.app
 */
import { writeFileSync } from 'node:fs';

const token = (process.env.APIFY_API_TOKEN || '').trim();
if (!token) {
  console.error('Error: Set APIFY_API_TOKEN first (free $5/mo credit at https://apify.com).');
  process.exit(1);
}

const domains = process.argv.slice(2);
const targetDomains = domains.length ? domains : ['cal.com', 'allbirds.com', 'linear.app'];

console.log(`Enriching ${targetDomains.length} domain(s) via LeadPulse B2B...`);

const res = await fetch(
  'https://api.apify.com/v2/acts/leadpulse-labs~leadpulse-b2b-enricher/run-sync-get-dataset-items?format=json&clean=true',
  {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${token}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      domains: targetDomains,
      maxPagesPerDomain: 3,
      includeDnsIntel: true,
      includeBuyingSignals: true,
    }),
  },
);

if (!res.ok) {
  throw new Error(`Apify HTTP ${res.status}: ${await res.text()}`);
}

const leads = await res.json();
writeFileSync('enriched-leads.json', JSON.stringify(leads, null, 2), 'utf8');
console.table(
  leads.map((l) => ({
    domain: l.domain,
    archetype: l.businessArchetype,
    tier: `${l.leadTier} (${l.leadScore})`,
    bestEmail: l.bestEmail || '-',
    mx: l.emailProvider,
    dmarc: l.dmarcPolicy,
    techCount: l.techCount,
  })),
);
console.log('Full JSON written to enriched-leads.json');
