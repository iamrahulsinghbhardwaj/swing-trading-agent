import pytest

from swingagent.config import Settings


def test_key_is_never_printed(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OPENAI_API_KEY", "not-a-real-key")
    settings = Settings()  # pyright: ignore[reportCallIssue]
    assert "not-a-real-key" not in repr(settings)
    assert settings.openai_api_key.get_secret_value() == "not-a-real-key"
