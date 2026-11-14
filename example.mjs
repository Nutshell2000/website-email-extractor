// Run: npm install && APIFY_TOKEN=... node example.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
  "websites": [
    "apify.com",
    "letsencrypt.org"
  ],
  "maxPagesPerSite": 5,
  "onlyDomainEmails": true
};

const run = await client.actor('spellzcode/website-contact-extractor').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();

for (const s of items) console.log(s.domain, s.status, s.primaryEmail ?? '', s.phones?.[0] ?? '');
