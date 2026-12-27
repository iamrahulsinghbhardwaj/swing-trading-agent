"""Fail if a file git would publish looks like a secret or private data.

Runs before every commit and in CI. It catches common mistakes, not every possible one.
"""

import re
import subprocess
import sys
from pathlib import Path

PATTERNS = {
    "OpenAI or Anthropic key": re.compile(r"\bsk-[A-Za-z0-9_-]{20,}"),
    "GitHub token": re.compile(r"\b(?:gh[pousr]_|github_pat_)[A-Za-z0-9_]{20,}"),
    "Google key or token": re.compile(r"\bAIza[A-Za-z0-9_-]{30,}|\b1//[A-Za-z0-9_-]{30,}"),
    "private key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "Azure key or signed link": re.compile(r"AccountKey=[A-Za-z0-9+/]{20,}|[?&]sig=[\w%+/-]{20,}"),
    "database password": re.compile(r"postgres(?:ql)?(?:\+\w+)?://[^\s:/@]+:[^\s@]+@"),
    "Indian PAN": re.compile(r"\b[A-Z]{3}[PCHFATBLJG][A-Z]\d{4}[A-Z]\b"),
}
PRIVATE_FILE = re.compile(
    r"(^|/)(\.env(?!\.example$)(\..*)?|token\.json|credentials\.json)$"
    r"|\.(pem|key|csv|xlsx|parquet|db|sqlite3?|dump|pdf)$"
    r"|^data/(?!filings/\.gitkeep$)"
)


def problems(name: str, text: str) -> list[str]:
    found = [f"{name}: this kind of file stays off GitHub"] if PRIVATE_FILE.search(name) else []
    for number, line in enumerate(text.splitlines(), 1):
        for label, pattern in PATTERNS.items():
            if pattern.search(line):
                found.append(f"{name}:{number}: looks like a {label}")
    return found


def main() -> int:
    command = ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"]
    names = [n for n in subprocess.check_output(command, text=True).split("\0") if n]
    found: list[str] = []
    for name in names:
        path = Path(name)
        if path.is_file():
            found += problems(name, path.read_text(errors="ignore"))
    print("\n".join(found) if found else f"No secrets found in {len(names)} files.")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
