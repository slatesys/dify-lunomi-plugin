# Privacy Policy — Lunomi Model Provider Plugin for Dify

This plugin connects your Dify workspace to the [Lunomi API](https://api.lunomi.io/v1) (or a custom OpenAI-compatible base URL configured in your credentials).

## Data Sent Externally

- **Prompts, conversation messages, tool definitions, and model parameters** are sent to `https://api.lunomi.io/v1/chat/completions` (or your overridden `endpoint_url`) to generate model completions.
- **Your Lunomi API key** is sent in the `Authorization: Bearer <key>` HTTP header for credential validation (`GET /v1/models`) and inference requests.

## Data Retention & Logging

- **Plugin:** This plugin stores no user data locally, collects no telemetry, and makes no network requests to any third-party endpoint outside your configured Lunomi base URL.
- **Lunomi API:** Lunomi operates with **zero data retention (ZDR)** — prompts and completions are processed in memory and are not logged or used for model training. Full policy: <https://lunomi.io/privacy>.
