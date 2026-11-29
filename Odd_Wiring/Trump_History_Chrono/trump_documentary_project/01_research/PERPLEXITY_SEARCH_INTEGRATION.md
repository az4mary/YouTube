# Perplexity Search API — project integration status

## Decision
Use the **Perplexity Search API** as the project's primary programmatic source-discovery layer. It returns ranked result records and query-relevant snippets; it does not generate a synthesized answer. This fits the documentary's need for source URLs, source metadata and repeatable retrieval for the claim ledger.

The Agent API is a different surface and is more appropriate only when the application specifically needs a synthesized, cited answer. The Orchestrator API has no web grounding. For this project's first integration, Search API is the correct API.

## Implementation
- Python was selected for this small utility because the existing project folder contains research documents and CSVs, but no existing application manifest or language toolchain.
- The official SDK is `perplexityai`; import is `from perplexity import Perplexity`.
- Client auth is sourced from `PERPLEXITY_API_KEY`; the key is never embedded in project files or printed.
- CLI: `tools/perplexity_search.py`.
- Dependency declaration: root `requirements.txt`.
- Tests: `tests/test_perplexity_search.py` (mocked client, no key/network required).
- Multi-query result lists are deduplicated by exact URL, preserving the first/highest-ranked occurrence.
- The utility supports up to five queries, `max_results` 1–20, `web` / `fast`, country, language, domain and date filters, recency and historical snapshot.

## Documentation discrepancy resolved
The current official Search API documentation does not list `search_context_size`; it is therefore not sent by this implementation. Snippets are extracted relevant text, not full pages. Source verification must fetch the underlying URLs using a supported page-fetch/Context workflow.

## Verification status
- Unit tests: **7 passed**.
- Compile/lint check: pending final project validation.
- SDK install: attempted with `python -m pip install perplexityai`, but this execution environment could not resolve PyPI due a DNS/network restriction. The dependency is declared but not installed here.
- Secret presence: `PERPLEXITY_API_KEY` is not configured in this environment.
- Real API smoke test: **not run**; a 200 response cannot be claimed until the SDK is installed and the owner sets the key in an environment accessible to the project.

## Owner setup
Create the key at https://console.perplexity.ai and set `PERPLEXITY_API_KEY` in the user's own terminal or secure runtime environment. Do not paste the key into chat. See `tools/README.md` for shell instructions and the smoke-test command.

## Official documentation read
- https://docs.perplexity.ai/llms.txt
- https://docs.perplexity.ai/docs/search/quickstart
- https://docs.perplexity.ai/docs/search/overview
- https://docs.perplexity.ai/docs/search/best-practices
- https://docs.perplexity.ai/docs/search/filters/domain-filter
- https://docs.perplexity.ai/api-reference/search-post
- https://docs.perplexity.ai/docs/sdk/overview
- https://docs.perplexity.ai/docs/sdk/error-handling
- https://docs.perplexity.ai/docs/sdk/best-practices
- https://docs.perplexity.ai/docs/getting-started/pricing
- https://docs.perplexity.ai/docs/admin/rate-limits-usage-tiers
