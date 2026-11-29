"""Project-local Perplexity Search API client for documentary research.

Uses Perplexity's official Python SDK and the Search API. The Search API returns
ranked source records; it does not synthesize an answer. The caller is responsible
for reviewing source quality and synthesizing claims against the retrieved pages.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any


class SearchConfigurationError(ValueError):
    """Raised when a Search API request is invalid before it is sent."""


def _value(item: Any, key: str, default: Any = None) -> Any:
    """Read a field from an SDK model or mapping without depending on internals."""
    if isinstance(item, Mapping):
        return item.get(key, default)
    return getattr(item, key, default)


def normalize_queries(query: str | Sequence[str]) -> str | list[str]:
    """Validate one query or up to five queries, preserving string/list shape."""
    if isinstance(query, str):
        cleaned = query.strip()
        if not cleaned:
            raise SearchConfigurationError("At least one non-empty query is required.")
        if len(cleaned.encode("utf-8")) > 8192:
            raise SearchConfigurationError("Each query must be at most 8192 UTF-8 bytes.")
        return cleaned

    if not isinstance(query, Sequence) or isinstance(query, (bytes, bytearray)):
        raise SearchConfigurationError("query must be a string or a sequence of strings.")

    cleaned_queries = [str(part).strip() for part in query]
    if not 1 <= len(cleaned_queries) <= 5:
        raise SearchConfigurationError("Provide between one and five queries.")
    if any(not part for part in cleaned_queries):
        raise SearchConfigurationError("Queries cannot be empty.")
    if any(len(part.encode("utf-8")) > 8192 for part in cleaned_queries):
        raise SearchConfigurationError("Each query must be at most 8192 UTF-8 bytes.")
    return cleaned_queries


def deduplicate_results(results: Sequence[Any]) -> list[dict[str, Any]]:
    """Keep the first ranked occurrence of each URL and retain documented fields."""
    seen_urls: set[str] = set()
    deduplicated: list[dict[str, Any]] = []

    for item in results:
        url = _value(item, "url")
        if not isinstance(url, str) or not url.strip() or url in seen_urls:
            continue
        seen_urls.add(url)

        record: dict[str, Any] = {
            "title": _value(item, "title", ""),
            "url": url,
            "snippet": _value(item, "snippet", ""),
        }
        for optional_field in ("date", "last_updated"):
            optional_value = _value(item, optional_field)
            if optional_value is not None:
                record[optional_field] = optional_value
        deduplicated.append(record)

    return deduplicated


def _validate_options(
    *,
    max_results: int,
    search_type: str,
    country: str | None,
    search_language_filter: Sequence[str] | None,
    search_domain_filter: Sequence[str] | None,
    search_after_date_filter: str | None,
    search_before_date_filter: str | None,
    last_updated_after_filter: str | None,
    last_updated_before_filter: str | None,
    search_recency_filter: str | None,
    snapshot_as_of: str | None,
) -> None:
    if not 1 <= max_results <= 20:
        raise SearchConfigurationError("max_results must be between 1 and 20 for web search.")
    if search_type not in {"web", "fast"}:
        raise SearchConfigurationError("search_type must be 'web' or 'fast'.")
    if country and (len(country) != 2 or not country.isalpha()):
        raise SearchConfigurationError("country must be a two-letter ISO country code.")
    if search_language_filter:
        if len(search_language_filter) > 20 or any(
            len(code) != 2 or not code.isalpha() for code in search_language_filter
        ):
            raise SearchConfigurationError("search_language_filter accepts up to 20 two-letter language codes.")
    if search_domain_filter:
        if len(search_domain_filter) > 200 or any(
            not domain or len(domain) > 253 for domain in search_domain_filter
        ):
            raise SearchConfigurationError("search_domain_filter accepts up to 200 non-empty entries of at most 253 characters.")

    publication_filters = (search_after_date_filter, search_before_date_filter)
    update_filters = (last_updated_after_filter, last_updated_before_filter)
    any_date_filter = any(publication_filters + update_filters) or bool(search_recency_filter)
    if snapshot_as_of and any_date_filter:
        raise SearchConfigurationError(
            "snapshot_as_of cannot be combined with publication, last-updated, or recency filters."
        )
    if search_recency_filter and search_recency_filter not in {"hour", "day", "week", "month", "year"}:
        raise SearchConfigurationError("search_recency_filter must be hour, day, week, month, or year.")
    if snapshot_as_of and search_type == "people":
        raise SearchConfigurationError("snapshot_as_of is not supported for people search.")


def create_client() -> Any:
    """Create the official SDK client without ever printing or logging the key."""
    api_key = os.environ.get("PERPLEXITY_API_KEY")
    if not api_key:
        raise RuntimeError(
            "PERPLEXITY_API_KEY is not set. Create a key in the Perplexity API Console "
            "and export it in your own terminal before running this command."
        )

    try:
        from perplexity import Perplexity
    except ImportError as exc:
        raise RuntimeError(
            "The official Perplexity SDK is not installed. Run: python -m pip install -r requirements.txt"
        ) from exc

    # The SDK retries transient 429s and honors Retry-After by default.
    return Perplexity(api_key=api_key, max_retries=2)


def search_web(
    query: str | Sequence[str],
    *,
    max_results: int = 10,
    search_type: str = "web",
    country: str | None = None,
    search_language_filter: Sequence[str] | None = None,
    search_domain_filter: Sequence[str] | None = None,
    search_after_date_filter: str | None = None,
    search_before_date_filter: str | None = None,
    last_updated_after_filter: str | None = None,
    last_updated_before_filter: str | None = None,
    search_recency_filter: str | None = None,
    snapshot_as_of: str | None = None,
    client: Any | None = None,
) -> dict[str, Any]:
    """Run a Perplexity Search request and return deduplicated structured results."""
    normalized_query = normalize_queries(query)
    _validate_options(
        max_results=max_results,
        search_type=search_type,
        country=country,
        search_language_filter=search_language_filter,
        search_domain_filter=search_domain_filter,
        search_after_date_filter=search_after_date_filter,
        search_before_date_filter=search_before_date_filter,
        last_updated_after_filter=last_updated_after_filter,
        last_updated_before_filter=last_updated_before_filter,
        search_recency_filter=search_recency_filter,
        snapshot_as_of=snapshot_as_of,
    )

    if client is None:
        client = create_client()

    request: dict[str, Any] = {
        "query": normalized_query,
        "max_results": max_results,
        "search_type": search_type,
    }
    optional_parameters = {
        "country": country.upper() if country else None,
        "search_language_filter": list(search_language_filter) if search_language_filter else None,
        "search_domain_filter": list(search_domain_filter) if search_domain_filter else None,
        "search_after_date_filter": search_after_date_filter,
        "search_before_date_filter": search_before_date_filter,
        "last_updated_after_filter": last_updated_after_filter,
        "last_updated_before_filter": last_updated_before_filter,
        "search_recency_filter": search_recency_filter,
        "snapshot_as_of": snapshot_as_of,
    }
    request.update({key: value for key, value in optional_parameters.items() if value is not None})

    response = client.search.create(**request)
    raw_results = _value(response, "results", []) or []
    return {
        "id": _value(response, "id"),
        "server_time": _value(response, "server_time"),
        "results": deduplicate_results(raw_results),
    }


def _load_sdk_errors() -> tuple[Any, Any, Any, Any]:
    """Return SDK exception classes lazily so unit tests need no network install."""
    import perplexity

    return (
        perplexity.AuthenticationError,
        perplexity.RateLimitError,
        perplexity.APIStatusError,
        perplexity.APIConnectionError,
    )


def _format_api_error(exc: Exception) -> str:
    """Create a safe diagnostic that excludes exception bodies and request headers."""
    status_code = getattr(exc, "status_code", None)
    if status_code == 401:
        return "HTTP 401: authentication failed. Check that PERPLEXITY_API_KEY is valid and active."
    if status_code == 429:
        response = getattr(exc, "response", None)
        headers = getattr(response, "headers", {}) or {}
        retry_after = headers.get("Retry-After") if hasattr(headers, "get") else None
        suffix = f" Retry after {retry_after} seconds." if retry_after else " Respect the service's Retry-After guidance before retrying."
        return "HTTP 429: Search API rate limit reached." + suffix
    if status_code:
        return f"HTTP {status_code}: Perplexity Search API request failed."
    return "Perplexity Search API connection failed. Check network connectivity and retry."


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Search the web with the Perplexity Search API.")
    parser.add_argument("--query", action="append", help="Search query; provide 1–5 times for multi-query search.")
    parser.add_argument("--max-results", type=int, default=10, help="Combined result limit (1–20).")
    parser.add_argument("--search-type", choices=("web", "fast"), default="web")
    parser.add_argument("--country", help="Two-letter country code, e.g. US.")
    parser.add_argument("--language", action="append", dest="languages", help="Two-letter language code; may be repeated.")
    parser.add_argument("--domain", action="append", dest="domains", help="Allowed/excluded domain; prefix with - to exclude.")
    parser.add_argument("--published-after", dest="search_after_date_filter", help="Publication date lower bound (MM/DD/YYYY).")
    parser.add_argument("--published-before", dest="search_before_date_filter", help="Publication date upper bound (MM/DD/YYYY).")
    parser.add_argument("--updated-after", dest="last_updated_after_filter", help="Last-updated date lower bound (MM/DD/YYYY).")
    parser.add_argument("--updated-before", dest="last_updated_before_filter", help="Last-updated date upper bound (MM/DD/YYYY).")
    parser.add_argument("--recency", choices=("hour", "day", "week", "month", "year"))
    parser.add_argument("--snapshot-as-of", help="RFC 3339 historical snapshot time with timezone.")
    parser.add_argument("--output", type=Path, help="Optional path for JSON output; stdout is used otherwise.")
    parser.add_argument("--smoke-test", action="store_true", help="Run a one-result request and print response shape only.")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    queries = args.query or ([] if args.smoke_test else [])
    if args.smoke_test and not queries:
        queries = ["Perplexity Search API official documentation"]
    if not queries:
        print("Error: provide at least one --query (or use --smoke-test).", file=sys.stderr)
        return 2

    try:
        result = search_web(
            queries[0] if len(queries) == 1 else queries,
            max_results=1 if args.smoke_test else args.max_results,
            search_type=args.search_type,
            country=args.country,
            search_language_filter=args.languages,
            search_domain_filter=args.domains,
            search_after_date_filter=args.search_after_date_filter,
            search_before_date_filter=args.search_before_date_filter,
            last_updated_after_filter=args.last_updated_after_filter,
            last_updated_before_filter=args.last_updated_before_filter,
            search_recency_filter=args.recency,
            snapshot_as_of=args.snapshot_as_of,
        )
    except (SearchConfigurationError, RuntimeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    except Exception as exc:  # SDK exceptions are classified without exposing their bodies.
        try:
            auth_error, rate_error, status_error, connection_error = _load_sdk_errors()
        except ImportError:
            print("Error: Search failed. Confirm the official Perplexity SDK is installed.", file=sys.stderr)
            return 1
        if isinstance(exc, (auth_error, rate_error, status_error, connection_error)):
            print(f"Error: {_format_api_error(exc)}", file=sys.stderr)
        else:
            print(f"Error: unexpected search failure ({type(exc).__name__}).", file=sys.stderr)
        return 1

    if args.smoke_test:
        sample_fields = sorted(result["results"][0].keys()) if result["results"] else []
        output: Any = {
            "status": "success",
            "response_shape": {
                "top_level_fields": ["id", "server_time", "results"],
                "result_fields": sample_fields or ["title", "url", "snippet", "date?", "last_updated?"],
                "result_count": len(result["results"]),
            },
        }
    else:
        output = result

    rendered = json.dumps(output, indent=2, ensure_ascii=False)
    if args.output and not args.smoke_test:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
        print(f"Saved {len(result['results'])} unique results to {args.output}")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
