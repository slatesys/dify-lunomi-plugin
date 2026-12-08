from collections.abc import Mapping

import requests
from dify_plugin import ModelProvider
from dify_plugin.errors.model import CredentialsValidateFailedError

from models.common import prepare_credentials


class LunomiModelProvider(ModelProvider):
    def validate_provider_credentials(self, credentials: Mapping) -> None:
        """Validate the Lunomi API key against GET /v1/models."""
        prepared = prepare_credentials(dict(credentials))
        api_key = (prepared.get("api_key") or "").strip()
        if not api_key:
            raise CredentialsValidateFailedError("Lunomi API key is required.")
        try:
            response = requests.get(
                f"{prepared['endpoint_url']}/models",
                headers={"Authorization": f"Bearer {api_key}"},
                timeout=(10, 30),
                allow_redirects=False,
            )
        except requests.RequestException as ex:
            raise CredentialsValidateFailedError(
                f"Could not reach {prepared['endpoint_url']}: {ex}"
            ) from ex

        if response.status_code != 200:
            raise CredentialsValidateFailedError(
                f"Lunomi rejected the credentials (HTTP {response.status_code}): {response.text[:300]}"
            )
