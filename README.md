# Swing trading agent

A guide for swing trading NSE shares, built brick by brick to learn AI engineering. Each evening it will email what to buy, hold or sell, with quotes from company filings. Every order is placed by hand.

**Status:** brick 1 of 23. Nothing here gives a trading signal yet.

- [High-level design](docs/HLD.md), including the flow diagram
- [The bricks](docs/BRICKS.md): what each one builds, teaches and needs to be done
- [Brick 1 lesson](docs/lessons/brick-01.md)

## How it works

<img src="docs/images/flow.png" alt="Flow: a timer starts one Python job that loads NSE prices and filings, reads the filings, applies the rules, has an AI analyst review the shortlist, then saves and emails the calls. You trade on Groww and log it, which feeds the next run." width="640">

This is the finished system, not what runs today. Purple uses AI, green is you, and the dotted line is what happens when data is missing. The AI analyst is the only agent.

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
