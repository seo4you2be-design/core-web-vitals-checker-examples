#!/usr/bin/env sh
# Run synchronously and get results as JSON (SEO-only mode, no Google key needed).
# Get your token at https://console.apify.com/settings/integrations
curl -s -X POST \
  "https://api.apify.com/v2/acts/seo4you2be~cwv-seo-monitor/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d @inputs/seo-only.json
