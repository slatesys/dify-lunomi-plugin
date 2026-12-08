"""Shared helpers for the Lunomi Dify model provider plugin."""

DEFAULT_ENDPOINT_URL = "https://api.lunomi.io/v1"


def build_endpoint_url(credentials: dict) -> str:
    """Resolve the Lunomi API base URL from credentials."""
    endpoint_url = (credentials.get("endpoint_url") or "").strip()
    if endpoint_url:
        return endpoint_url.rstrip("/")
    return DEFAULT_ENDPOINT_URL


def prepare_credentials(credentials: dict) -> dict:
    """Return a copy of credentials with normalized endpoint_url."""
    prepared = dict(credentials)
    prepared["endpoint_url"] = build_endpoint_url(prepared)
    return prepared
