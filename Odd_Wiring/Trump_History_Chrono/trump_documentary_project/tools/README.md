# Project research search tool

This folder contains the project's local research utilities. The Perplexity integration uses the **official Python SDK** and the Perplexity Search API (`POST https://api.perplexity.ai/search`). It returns ranked source records, not a synthesized answer.

## Setup

From the project root:

```bash
python -m venv .venv
source .venv/bin/activate                 # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create an API key in the [Perplexity API Console](https://console.perplexity.ai). Set it locally in the terminal; never paste it into project files, commit it, or send it in chat.

macOS / Linux:

```bash
export PERPLEXITY_API_KEY="your-key-from-the-console"
test -n "$PERPLEXITY_API_KEY" && echo "PERPLEXITY_API_KEY is set" || echo "PERPLEXITY_API_KEY is not set"
```

Windows PowerShell:

```powershell
$env:PERPLEXITY_API_KEY = "your-key-from-the-console"
if ($env:PERPLEXITY_API_KEY) { "PERPLEXITY_API_KEY is set" } else { "PERPLEXITY_API_KEY is not set" }
```

The application reads `PERPLEXITY_API_KEY` from the environment. The key is never written to output. `.env` files are ignored by Git if you choose to use one locally.

## Example invocation

Single query:

```bash
python tools/perplexity_search.py \
  --query "Trump v. Barbara Supreme Court opinion birthright citizenship" \
  --country US --language en --max-results 10 \
  --domain supremecourt.gov --domain congress.gov \
  --output 01_research/search-results-birthright.json
```

Multi-query request (one API request, up to five queries; `max_results` is a combined cap):

```bash
python tools/perplexity_search.py \
  --query "Trump Organization financial disclosures court records" \
  --query "Trump casino bankruptcy primary sources" \
  --query "Trump business licensing agreements court filings" \
  --max-results 18 --country US --language en
```

Smoke test (prints response shape only):

```bash
python tools/perplexity_search.py --smoke-test
```

## Supported controls

- One query or 1–5 queries in the same request.
- `--max-results` from 1 to 20 across the combined result set.
- `--search-type web` (standard) or `--search-type fast`.
- Country, language, domain allow/deny list, publication dates, last-updated dates, recency, and historical snapshot.
- Duplicate URLs are removed while preserving the first (highest-ranked) occurrence.
- The response fields retained are `title`, `url`, `snippet`, and optional `date` / `last_updated`, plus request metadata.

The current published Search API reference does **not** document `search_context_size`; that parameter is not sent. Search result snippets are query-relevant extracts and are not full-page content. Use the Context API or a page-fetch tool for full source text when needed. Use the Agent API only when a synthesized answer with citations is required; the documentary's initial retrieval layer needs ranked raw sources, so Search API remains the correct first integration.

## Errors and retries

The official SDK retries transient rate limits and honors `Retry-After` (two retries are configured here). The CLI reports authentication failure as HTTP 401 and rate limiting as HTTP 429 without printing exception bodies, request headers, or the API key. Check the Perplexity API Console for key validity, usage and billing if the request fails.

## Tests

The unit tests use a mocked SDK client and do not require an API key or network:

```bash
python -m unittest discover -s tests -v
```

A real 200-response smoke test requires the user-owned key in the terminal environment.

## Official references

- https://docs.perplexity.ai/llms.txt
- https://docs.perplexity.ai/docs/search/quickstart
- https://docs.perplexity.ai/docs/search/best-practices
- https://docs.perplexity.ai/docs/search/filters/domain-filter
- https://docs.perplexity.ai/api-reference/search-post
- https://docs.perplexity.ai/docs/sdk/overview
- https://docs.perplexity.ai/docs/sdk/error-handling
- https://docs.perplexity.ai/docs/getting-started/pricing
