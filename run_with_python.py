"""Run the Core Web Vitals Checker from Python and print pages that regressed.

pip install apify-client
export APIFY_TOKEN=...   # https://console.apify.com/settings/integrations
"""
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("seo4you2be/cwv-seo-monitor").call(run_input={
    "urls": [{"url": "https://example.com/"}],
    # "googleApiKey": os.environ.get("GOOGLE_API_KEY"),  # optional: adds Core Web Vitals
    "monitorName": "example-com",
})

for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    flag = "REGRESSION" if item.get("regression") else "ok"
    print(f'{flag:10} {item["url"]}  CWV={item.get("cwvAssessment")}  '
          f'issues={item.get("seoIssues")}  aiBlocked={item.get("aiBlockedBots")}')
