# Core Web Vitals Checker – examples

These are examples for the **[Core Web Vitals Checker – Bulk Page Speed & SEO Audit](https://apify.com/seo4you2be/cwv-seo-monitor)** Actor on Apify. It audits a list of URLs, or a whole sitemap, and returns one JSON row per page.

- **SEO-only mode, no API key:** HTTP status, indexability, canonical, title, meta and H1, JSON-LD schema, and AI-crawler access (GPTBot, ClaudeBot, PerplexityBot, Google-Extended, CCBot…) plus llms.txt.
- **Full mode, with your free Google API key:** everything above plus real-user Core Web Vitals (LCP, INP, CLS at p75), Lighthouse Performance, Accessibility and SEO scores, and regression alerts between scheduled runs.

## Examples

| File | What it shows |
|---|---|
| [`inputs/seo-only.json`](inputs/seo-only.json) | Smallest input, no key |
| [`inputs/full-weekly-monitor.json`](inputs/full-weekly-monitor.json) | Weekly sitemap monitor with regression alerts |
| [`run_with_curl.sh`](run_with_curl.sh) | Run synchronously from the command line and get JSON back |
| [`run_with_python.py`](run_with_python.py) | Run from Python and print the pages that regressed |

## Typical uses

- **Weekly CWV regression check for clients.** Schedule the Actor with `monitorName` set to the client's name, then connect Slack or email to rows where `regression = true`.
- **AI visibility (GEO) audit.** Find out whether `robots.txt` blocks AI crawlers. Many CDNs now block them by default.
- **Bulk technical SEO sanity check after a deploy or a migration.** Catches new `noindex` tags, broken canonicals and 4xx/5xx pages.
- **Tool for AI agents.** Call it through the [Apify MCP server](https://mcp.apify.com). The input is an array of URLs and the output is predictable JSON.

## Pricing

Pay per page on Apify, with no subscription:

- **SEO-only:** $1.50 per 1,000 pages
- **Full Core Web Vitals:** $1.50 per 1,000 pages
- **25-week CrUX trend:** $2 per 1,000 pages, optional
- **Link check (broken links, redirect chains):** $0.50 per 1,000 unique links, optional

Current prices are always on the [Pricing tab](https://apify.com/seo4you2be/cwv-seo-monitor/pricing).

Pages that cannot be audited are not charged.

---

Not affiliated with Google. Core Web Vitals, PageSpeed Insights and Lighthouse are trademarks of Google LLC.
