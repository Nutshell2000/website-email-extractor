# Website Email Extractor: emails, phones and socials from company websites

Give it a list of company websites, get back the emails, phone numbers and social profiles each one publishes, with the contact page they came from. Decodes Cloudflare-protected emails, filters junk matches and drops addresses at domains that cannot receive mail.

This repo is a working example of calling the [Website Email Extractor](https://apify.com/spellzcode/website-contact-extractor) Apify actor from Node.js, Python, or without code. The actor runs on Apify's cloud; you pay per result and Apify's free plan includes $5 of monthly credit.

Made by SpellzCode, who also run the actor. Not affiliated with any site named here.

## What people use it for

- Turn a list of company domains into contactable leads
- Fill in missing contact details in a CRM
- Find the right general inbox (info@, contact@) for partnership requests

## Quick start without code

1. Open **[the actor on Apify](https://apify.com/spellzcode/website-contact-extractor)** and sign in (free).
2. Paste your inputs, press **Start**.
3. Download the results as CSV, Excel or JSON, or connect them to Google Sheets, Make, Zapier or n8n.

## Quick start with code

Get an API token at [console.apify.com/settings/integrations](https://console.apify.com/settings/integrations), then:

```bash
git clone https://github.com/Nutshell2000/website-email-extractor.git
cd website-email-extractor
npm install
APIFY_TOKEN=your_token node example.mjs
```

Node.js ([example.mjs](example.mjs)):

```js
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
```

Python ([example.py](example.py)):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "websites": [
        "apify.com",
        "letsencrypt.org"
    ],
    "maxPagesPerSite": 5,
    "onlyDomainEmails": True
}

run = client.actor("spellzcode/website-contact-extractor").call(run_input=run_input)
for s in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(s.get('domain'), s.get('status'), s.get('primaryEmail'), (s.get('phones') or [''])[0])
```

## Input

```json
{
  "websites": [
    "apify.com",
    "letsencrypt.org"
  ],
  "maxPagesPerSite": 5,
  "onlyDomainEmails": true
}
```

All fields are described on the actor's **Input** tab.

## Output (one row)

```json
{
  "website": "https://internetstiftelsen.se/",
  "domain": "internetstiftelsen.se",
  "companyName": "Internetstiftelsen",
  "status": "ok",
  "primaryEmail": "info@internetstiftelsen.se",
  "emails": [
    {
      "email": "info@internetstiftelsen.se",
      "type": "role",
      "sameDomain": true,
      "mailServerFound": true,
      "sourceUrl": "https://internetstiftelsen.se/"
    }
  ],
  "phones": [
    "+4684523500"
  ],
  "socials": {
    "linkedin": "https://www.linkedin.com/company/internetstiftelsen"
  },
  "contactPageUrl": "https://internetstiftelsen.se/kontakta-din-kundtjanst/"
}
```

## Price

$1.50 per 1,000 websites where contacts were found; sites with nothing are free. Apify's paid plans get 10% to 30% off. Each run also has Apify's standard $0.00005 start charge.

## Limits

- Reads the HTML a site serves; contacts that only appear after JavaScript runs can be missed.
- Respects robots.txt by default.
- Named people's addresses are personal data; many countries restrict unsolicited e-mail even to businesses.

## Guide

A longer walk-through: [getting the contact email from 500 company websites hidden addresses junk matches and dead domains](https://dev.to/spellzcode/getting-the-contact-email-from-500-company-websites-hidden-addresses-junk-matches-and-dead-domains-3ehn)

## More tools

[All SpellzCode Apify actors](https://github.com/Nutshell2000/spellzcode-apify-actors): LinkedIn, TikTok and Threads profiles, company registers, contact details, email cleaning, PDFs, jobs, reviews and SEO.

## License

The example code in this repo is MIT licensed.
