# Swing Trading Agent

[![ci](https://github.com/iamrahulsinghbhardwaj/swing-trading-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/iamrahulsinghbhardwaj/swing-trading-agent/actions/workflows/ci.yml)

A decision-support system for swing trading Indian equities (NSE). Fixed rules choose the shares and set the exits. An LLM analyst reads company filings, explains each call with verified quotes, and can block a buy. A person places every order.

The question it is built to answer: **does an LLM add anything measurable to a rules-based strategy?** The analyst will run its own paper portfolio alongside the rules and the index to find out.

> **Status: early build, stage 1 of 6.** The design, checks and CI are in place, and the first LLM component is in progress. The system described below is the target, and nothing here produces a trading signal yet.

## Architecture

<img src="docs/images/flow.png" alt="Flow: a timer starts one Python job that loads NSE prices and filings, reads the filings, applies the rules, has an AI analyst review the shortlist, then saves and emails the calls. Trades are placed by hand on Groww and logged, which feeds the next run." width="640">

One Python codebase and one Postgres database. The live runs and the backtest share the same rule functions.

## Design decisions

| Decision | Why |
| --- | --- |
| Rules decide, the LLM reviews | Rules can be backtested. An LLM cannot be, fairly, because its training data already contains the outcome |
| Code verifies every quote | A red flag counts only if its quote appears word for word in the filing |
| Numbers come from code | The model writes the explanation, never the figures |
| Filings are untrusted input | They can carry prompt injection, so no tool the model can reach changes data or sends anything |
| Failures stop buys, never sells | Missing data or an unavailable analyst blocks new positions, while exits still run |
| Runs are reproducible | Inputs and model answers are stored, so re-running a date gives the same calls |

The [high-level design](docs/HLD.md) covers the trading rules, data sources, failure modes, costs and risks.

## Roadmap

| Stage | Delivers | Status |
| --- | --- | --- |
| 1. Filing reader | Typed facts from filings, an eval set, a multi-provider gateway and cost controls | In progress |
| 2. Rules and backtest | Adjusted price history, the rules engine, and a backtest with real trading costs | Planned |
| 3. Daily operation | Scheduled runs, email and a trade journal | Planned |
| 4. Search over filings | Document parsing, hybrid retrieval and retrieval metrics | Planned |
| 5. Analyst agent | Tool use, tracing, guardrails and an LLM judge | Planned |
| 6. Beyond the API | An MCP server and a small local model | Planned |

Each stage is split into small parts with a measurable "done when" in the [build plan](docs/BRICKS.md).

## Getting started

Needs [uv](https://docs.astral.sh/uv/), which installs Python 3.12 for you.

```sh
git clone https://github.com/iamrahulsinghbhardwaj/swing-trading-agent.git
cd swing-trading-agent
uv sync
uv run pre-commit install
uv run pytest
```

To call a model, copy `.env.example` to `.env` and add an OpenAI API key. The tests do not need one.

## Development

```sh
uv run ruff check . && uv run ruff format --check . && uv run pyright && uv run pytest
```

CI runs these checks and a secret scan on every pull request and every push to `main`.

| Path | Contents |
| --- | --- |
| `byhand/` | Core AI code, written without a coding agent or a framework first |
| `src/swingagent/` | Application code |
| `scripts/` | Repository checks |
| `tools/` | Development aids, such as a local stand-in for the OpenAI API |
| `tests/` | Test suite |
| `docs/` | Design, build plan and lessons |

## Disclaimer

A personal engineering project, not investment advice.

## Copyright

© 2026 Rahul Singh Bharadwaj. All rights reserved. Shared for viewing, not for reuse.
