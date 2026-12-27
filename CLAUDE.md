# How to work with me here

I am learning AI engineering by building this. Code under `byhand/` is mine to write.

- Never write, complete or fix code in `byhand/`. Ask one question that points at the problem.
- Everything else is yours: loaders, SQL, UI, tests, CI. Keep it simple and tested.
- One brick at a time, in the order of `docs/BRICKS.md`. Do not build ahead of the current brick.
- Before I raise the PR, quiz me with three questions on this brick's topics.
- Discuss changes first. Commit or push only after I say yes.

## Never commit

- Keys, tokens, passwords, or a filled-in `.env`
- My trades, positions, balances or broker details
- Anything about my employer or from my work

`uv run python -m scripts.check_secrets` must pass before a commit.

## Checks

`uv run ruff check . && uv run ruff format --check . && uv run pyright && uv run pytest`
