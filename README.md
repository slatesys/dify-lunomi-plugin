# Lunomi Model Provider Plugin for Dify

Official-style Dify model provider plugin for [Lunomi](https://lunomi.io), serving 1M-context uncensored open-weight FP8 models with structured tool calling, automatic prefix caching, and zero data retention.

- **Source repository:** <https://github.com/slatesys/dify-lunomi-plugin>
- **API documentation:** <https://lunomi.io/docs>
- **Pricing:** <https://lunomi.io/pricing>
- **Privacy (ZDR):** <https://lunomi.io/privacy>

## Predefined Models

| Model ID | Context Window | Max Output | Input / Output (per 1M) | Tool Calling |
| --- | ---: | ---: | --- | :---: |
| `deepseek-v4.1-flash-uncensored` | 1,048,576 | 32,768 | $0.18 / $0.75 ($0.035 cached) | Yes |
| `deepseek-v4.1-flash-uncensored-nothink` | 1,048,576 | 32,768 | $0.18 / $0.75 ($0.035 cached) | Yes |
| `qwen4-35b-a3b-uncensored` | 1,048,576 | 32,768 | $0.08 / $0.30 ($0.012 cached) | Yes |
| `qwen4-35b-a3b-uncensored-nothink` | 1,048,576 | 32,768 | $0.08 / $0.30 ($0.012 cached) | Yes |

## Setup

1. Install the **Lunomi** plugin from the Dify Marketplace.
2. Create an API key at <https://lunomi.io/keys>.
3. Open **Settings → Model Provider → Lunomi**, paste your API key, and optionally override `API Base URL` (defaults to `https://api.lunomi.io/v1`).
4. Credential validation verifies your key against `GET /v1/models`.

## Network & Credentials

- Required credential: `api_key` (Lunomi API key from <https://lunomi.io/keys>).
- Optional credential: `endpoint_url` (defaults to `https://api.lunomi.io/v1`).
- Outbound host: `api.lunomi.io` (HTTPS).
