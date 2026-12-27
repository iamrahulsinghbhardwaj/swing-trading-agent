import pytest

from scripts.check_secrets import problems

# Built from parts, so this file does not trip the check itself.
SECRETS = [
    "sk-" + "a1B2" * 8,
    "ghp_" + "a1B2" * 9,
    "-----BEGIN " + "PRIVATE KEY-----",
    "postgresql://me:" + "hunter2@db.example.com/swing",
    "ABCPE" + "1234F",
]


@pytest.mark.parametrize("secret", SECRETS)
def test_finds_secrets(secret: str) -> None:
    assert problems("notes.md", f"text {secret} text")


@pytest.mark.parametrize("name", [".env", ".env.local", "data/filings/a.txt", "trades.csv"])
def test_blocks_private_files(name: str) -> None:
    assert problems(name, "")


@pytest.mark.parametrize("name", [".env.example", "data/filings/.gitkeep", "docs/HLD.md"])
def test_allows_ordinary_files(name: str) -> None:
    assert problems(name, "OPENAI_API_KEY=\nBearer $OPENAI_API_KEY") == []
