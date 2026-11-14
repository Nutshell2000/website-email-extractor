# Run: pip install apify-client && APIFY_TOKEN=... python example.py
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
