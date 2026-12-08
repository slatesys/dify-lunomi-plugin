"""Unit tests for the Lunomi Dify model provider plugin."""

from pathlib import Path
from unittest import mock

import pytest
import yaml
from dify_plugin.errors.model import CredentialsValidateFailedError

from models.common import DEFAULT_ENDPOINT_URL, build_endpoint_url, prepare_credentials
from provider.lunomi import LunomiModelProvider

ROOT = Path(__file__).resolve().parent.parent


def test_build_endpoint_url_defaults_and_trims() -> None:
    assert build_endpoint_url({}) == DEFAULT_ENDPOINT_URL
    assert build_endpoint_url({"endpoint_url": "  "}) == DEFAULT_ENDPOINT_URL
    assert (
        build_endpoint_url({"endpoint_url": "https://proxy.example/v1/"})
        == "https://proxy.example/v1"
    )


def test_prepare_credentials_does_not_mutate_input() -> None:
    raw = {"api_key": "sk-test"}
    prepared = prepare_credentials(raw)
    assert prepared["endpoint_url"] == DEFAULT_ENDPOINT_URL
    assert "endpoint_url" not in raw


def test_validate_provider_credentials_succeeds_on_200() -> None:
    provider = LunomiModelProvider.__new__(LunomiModelProvider)
    fake_resp = mock.MagicMock(status_code=200, text='{"data":[]}')
    with mock.patch("provider.lunomi.requests.get", return_value=fake_resp) as get_mock:
        provider.validate_provider_credentials({"api_key": "sk-lunomi-test"})
    get_mock.assert_called_once_with(
        "https://api.lunomi.io/v1/models",
        headers={"Authorization": "Bearer sk-lunomi-test"},
        timeout=(10, 30),
        allow_redirects=False,
    )


def test_validate_provider_credentials_rejects_401() -> None:
    provider = LunomiModelProvider.__new__(LunomiModelProvider)
    fake_resp = mock.MagicMock(status_code=401, text="Unauthorized")
    with (
        mock.patch("provider.lunomi.requests.get", return_value=fake_resp),
        pytest.raises(CredentialsValidateFailedError, match="HTTP 401"),
    ):
        provider.validate_provider_credentials({"api_key": "bad-key"})


def test_validate_provider_credentials_rejects_empty_key() -> None:
    provider = LunomiModelProvider.__new__(LunomiModelProvider)
    with pytest.raises(CredentialsValidateFailedError, match="required"):
        provider.validate_provider_credentials({"api_key": "   "})


def test_manifest_and_model_yamls_are_valid() -> None:
    manifest = yaml.safe_load((ROOT / "manifest.yaml").read_text(encoding="utf-8"))
    assert manifest["author"] == "slatesys"
    assert manifest["name"] == "lunomi"
    assert manifest["tags"] == ["agent"]
    assert manifest["contact"] == "support@lunomi.io"
    assert (ROOT / manifest["privacy"]).is_file()
    assert (ROOT / "_assets" / manifest["icon"]).is_file()
    assert (ROOT / "_assets" / manifest["icon_dark"]).is_file()

    positions = yaml.safe_load((ROOT / "models/llm/_position.yaml").read_text(encoding="utf-8"))
    assert len(positions) == 4
    for model_id in positions:
        data = yaml.safe_load((ROOT / f"models/llm/{model_id}.yaml").read_text(encoding="utf-8"))
        assert data["model"] == model_id
        assert data["model_properties"]["context_size"] == 1048576
