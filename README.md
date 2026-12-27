# Swing trading agent

A guide for swing trading NSE shares, built brick by brick to learn AI engineering. Each evening it will email what to buy, hold or sell, with quotes from company filings. Every order is placed by hand.

**Status:** brick 1 of 23. Nothing here gives a trading signal yet.

- [High-level design](docs/HLD.md), including the flow diagram
- [The bricks](docs/BRICKS.md): what each one builds, teaches and needs to be done
- [Brick 1 lesson](docs/lessons/brick-01.md)

## Setup

Needs [uv](https://docs.astral.sh/uv/). It installs Python 3.12 for you.

```
git init
uv sync
uv run pre-commit install
uv run pytest
```

Then copy `.env.example` to `.env` and put your OpenAI key in `.env`.

## Layout

| Folder | Holds |
| --- | --- |
| `byhand/` | The core AI code, written without a coding agent |
| `src/swingagent/` | Everything else that runs |
| `tools/` | Learning aids, such as a stand-in for the OpenAI API |
| `data/` | Filings and prices. Ignored by git |
| `notes/` | What each brick taught. No trades or personal details |

## What never goes in this repo

Keys, trades, positions, broker details or anything from work. `.gitignore` covers the usual files, and `scripts/check_secrets.py` runs before each commit and in CI.

This is a learning project, not investment advice.
