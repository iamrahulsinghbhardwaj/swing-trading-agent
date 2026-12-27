# Swing trading agent: high-level design

## Summary

Build a guide for swing trading NSE shares, one brick at a time, and learn AI engineering from every brick. Each evening it emails what to buy, hold or sell. You place every order by hand on Groww.

- **Goal:** learning comes first. The ₹10,000 pot is the scoreboard, and a 20% year on it is ₹2,000.
- **Who decides:** fixed rules shortlist shares and set the exits. An AI analyst reads the filings, explains each call with quotes, and can block a buy.
- **The experiment:** the analyst also runs its own paper portfolio, so the numbers show whether an LLM adds anything.
- **How it gets built:** 23 bricks plus one optional, with no deadline. Each adds a working part and teaches a few topics. The plan is in [BRICKS.md](BRICKS.md) and the first lesson in [lessons/brick-01.md](lessons/brick-01.md).
- **AI budget:** about ₹2,000 a month, treated as course fees and kept apart from the trading result.

Every threshold here is a starting value to test, not investment advice.

## Architecture

One Python codebase and one Postgres database run everything. The rules are plain functions shared by the live runs and the backtest.

```mermaid
flowchart TD
    NSE["<b>NSE daily files</b><br/><small>prices, splits, risk flags</small>"]
    TIMER["<b>Azure Logic App</b><br/><small>20:00, 08:00, Sat 10:00 IST</small>"]
    FIL["<b>Company filings</b><br/><small>NSE, with BSE as backup</small>"]
    RUN["<b>GitHub Actions run</b><br/><small>one Python job</small>"]
    LOAD["<b>Load and check data</b><br/><small>prices and new filings</small>"]
    NOBUY["<b>No new buys</b><br/><small>sells still run</small>"]
    READER["<b>Filing reader</b><br/><small>facts with exact quotes</small>"]
    RULES["<b>Rules engine</b><br/><small>shortlist, size, stop, exits</small>"]
    ANALYST["<b>AI analyst</b><br/><small>the only agent: picks its own steps, can block a buy</small>"]
    SAVE["<b>Save and email</b><br/><small>buy, hold or sell, and why</small>"]
    DB[("<b>Postgres</b><br/><small>prices, filings, calls, trades</small>")]
    GW["<b>Model gateway</b><br/><small>LiteLLM: OpenAI or Claude</small>"]
    MCP["<b>Claude in VS Code</b><br/><small>asks through MCP</small>"]
    INBOX(["<b>Inbox</b><br/><small>what to do, and why</small>"])
    TRADE(["<b>You trade on Groww</b><br/><small>order and stop by hand</small>"])
    UI["<b>Web UI</b><br/><small>log trades, see results</small>"]

    TIMER --> RUN
    NSE --> RUN
    FIL --> RUN
    RUN --> LOAD --> READER --> RULES --> ANALYST --> SAVE --> INBOX --> TRADE --> UI
    LOAD -. "if it fails" .-> NOBUY
    READER --> DB
    DB --> RULES
    DB --> ANALYST
    SAVE --> DB
    UI -- "feeds next run" --> DB
    READER <--> GW
    ANALYST <--> GW
    DB --> MCP

    classDef ai fill:#EEEDFE,stroke:#534AB7,color:#26215C
    classDef agent fill:#CECBF6,stroke:#534AB7,stroke-width:3px,color:#26215C
    classDef you fill:#E1F5EE,stroke:#0F6E56,color:#04342C
    class READER,GW ai
    class ANALYST agent
    class INBOX,TRADE you
```

Light purple uses a model for one fixed step. Dark purple is the agent. Green is you. The dotted line is a failure.

The loop closes through you: a fill you do not log is a position the exit rules cannot see.

### Daily schedule

| Run | Time (IST) | What it does | Email |
| --- | --- | --- | --- |
| Decide | 20:00 on trading days | Loads the day's files, runs the rules, has the LLM read filings, saves tomorrow's calls | Plan for tomorrow |
| Confirm | 08:00 on trading days | Checks overnight filings and news on planned buys and holdings, and cancels any buy that no longer stands | Final list, with changes marked |
| Review | 10:00 on Saturday | Re-ranks every holding, applies the rank exit, writes the weekly report | Results against the index |

There is no run during market hours. Live prices need [Groww's API at ₹499 a month plus tax](https://groww.in/blog/api-trading-on-groww), which is 60% of the pot every year. The GTT order covers that gap.

### When something fails

- **Missing file or failed check:** no new buys that day, and the email says why. Exits still run on the last good prices.
- **Missed run:** the evening job retries until NSE's files appear, and the morning email says if it never got them.
- **Doubt about a past call:** re-running any date gives the same calls, because inputs are stored and LLM answers are saved.
- **Lost database:** a copy goes to Azure Blob every night. Prices can be downloaded again, but your trade log cannot.

## What ₹10,000 changes

At this size, charges matter more than the signal. The guide holds at most two shares and trades rarely.

| Position | Groww's charges, buy and sell | Rise needed to break even |
| --- | --- | --- |
| ₹1,000 | ₹38 | 3.8% |
| ₹2,000 | ₹40 | 2.0% |
| ₹5,000 | ₹47 | 0.9% |
| ₹10,000 | ₹70 | 0.7% |

These follow [Groww's price list](https://groww.in/pricing): at least ₹5 brokerage each way, ₹20 in depository fees per sale, 18% GST on both, and 0.1% securities tax each way.

Ten ₹1,000 positions held 30 trading days each would cost about ₹2,700 a year, or 27% of the pot. Two ₹5,000 positions held 60 trading days each cost about ₹330, or 3%.

The rules copy a known idea, momentum: shares that have been rising tend to keep rising for a while. NSE's momentum index [beat its parent by about four points a year](https://www.niftyindices.com/docs/default-source/indices/nifty200-momentum-30/momentum-strategy-whitepaper_2026.pdf) from 2005 to early 2026. It [has trailed](https://www.niftyindices.com/Index_Dashboard/Index_Dashboard_NOV2026.pdf) over the last one, three and five years, so treat a win as a bonus.

## Before the first real trade

Building and paper trading can start now. Real trades wait for these checks.

- **Personal-dealing rules.** Check any rules that apply to your own trading before the first real order.
- **SEBI's algo rules.** They cover orders sent through a broker API. You place orders by hand, so they do not apply.
- **Sharing the calls.** Keep them to yourself. Selling or publishing them would bring in SEBI's Research Analyst registration (not re-checked for this draft).
- **Tax.** Gains on shares sold within 12 months are taxed at [20%](https://univest.in/blogs/capital-gains-tax-on-shares-fy-2026-27-stcg-ltcg-stt) plus cess. The journal exports what you need for filing.

## How it decides

The guide never forecasts a top or a bottom. It buys shares that are already rising, cuts losers at a fixed size, and holds winners until the trend breaks.

### Buying

| Step | Question | Starting rule |
| --- | --- | --- |
| 1. Universe | What can it buy? | The 500 most-traded NSE shares over the past six months, priced ₹50 to ₹1,000, listed at least a year, and on no exchange surveillance list |
| 2. Market check | How much to invest? | Two tests: Nifty 500 above its 200-day average, and more than half the universe above theirs. Both pass: two positions. One: one position. Neither: no new buys |
| 3. Rank | Which shares? | 6- and 12-month returns divided by volatility. Keep the top 20% |
| 4. Entry | Which day? | A 50-day closing high on at least 1.5 times normal volume. Buy next morning if the price is within 2% of that close. Skip if results are due within three trading days |
| 5. Size | How many shares? | Up to ₹5,000 each, in two different sectors. Smaller if the stop would lose more than ₹400 |

For example, a ₹400 share that moves about ₹12 a day gets a stop ₹30 lower, at ₹370. You buy 12 shares for ₹4,800. If the stop hits, you lose ₹360 plus about ₹46 in charges.

### Selling

| Exit | Starting rule | What you do on Groww |
| --- | --- | --- |
| Stop-loss | 2.5 times the 20-day average daily range (ATR) below the buy price | Place a GTT sell order the day you buy |
| Trailing stop | 3 times ATR below the highest close since you bought. It only moves up | Raise the GTT when the evening email says so |
| Time stop | Gain still smaller than the original risk after 60 trading days | Sell next morning |
| Rank exit | Falls out of the top 40% at the Saturday review | Sell on Monday |
| Broken story | A filing shows fraud, an auditor quitting, a jump in pledged shares or a guidance cut, flagged with a quote | Read it and decide |

A [GTT order](https://groww.in/help/stocks/sx-dashboard/what-is-gtt-39) waits for up to a year and goes in when the price hits your trigger. Selling from your demat account may still need a PIN unless you have [signed a DDPI](https://www.kotaksecurities.com/investing-guide/share-market/gtt-order-in-stock-trading), a one-time permission. Check that in Groww before relying on a GTT stop.

If the pot falls to ₹8,500, the guide stops suggesting buys until you have reviewed it.

## What the AI does

Rules pick the shares. The AI reads, explains and challenges. You build each part and score it before the next one leans on it.

| Part | Job | Brick |
| --- | --- | --- |
| Filing reader | Turns a filing into typed facts with quotes | 1 to 3 |
| Model gateway | One door to every model, with caching, fallback and a cost log | 4, 5 |
| Email writer | Explains the day's calls in plain words | 10 |
| Library | Finds the right passages across filings, reports and transcripts | 12 to 16 |
| Analyst | Researches a shortlisted share with tools and writes the memo | 17 to 21 |
| Small local model | Sorts filings so the paid model reads fewer | 23 |

The analyst's own picks stay on paper because the evidence for LLM stock picking is weak. Over 20 years and more than 100 stocks, the gains claimed for LLM strategies [largely disappeared](https://arxiv.org/pdf/2611.40358). An LLM's picks cannot be backtested fairly either, because the model has already read what happened. The paper portfolio tests the analyst on days nobody has seen yet.

Four safeguards hold from the brick that adds them:

- **Quotes are verified (brick 2).** Every red flag needs a word-for-word quote. Code checks it against the filing and drops the flag if it is missing.
- **Numbers come from code (brick 10).** The model only writes the words around them.
- **Filings are untrusted text (brick 19).** No tool the model can reach changes data or sends anything.
- **No check, no buy (brick 21).** If the analyst is down, new buys wait. Sells never depend on it.

### OpenAI or Claude

Start on OpenAI. Brick 4 makes the provider a setting, and brick 3's labels show which one misses fewer red flags.

| Tier | OpenAI, per million tokens in / out | Claude, per million tokens in / out |
| --- | --- | --- |
| Cheap | GPT-6 Luna: $0.10 / $0.50 | Haiku 5.5: $0.10 / $0.50 |
| Mid | GPT-6.2 Sol: $2 / $10 | Sonnet 5.6: $2 / $10 |
| Top | GPT-6.3 Astra: $8 / $40 | Opus 5.6: $4 / $20 |

Prices are from [OpenAI](https://developers.openai.com/api/docs/pricing?lang=en) and [Anthropic](https://platform.claude.com/docs/en/about-claude/pricing), December 2026. Both charge half for batch jobs.

### AI budget

About ₹2,000 a month covers it: up to ₹900 for nightly runs once the analyst is live, and the rest for evals and experiments. Scoring 50 filings once costs about ₹42 on the mid tier. Set a monthly budget on the API project before the first call.

## Data sources

The guide runs on free files from NSE's archive server. Full filing text is the one weak spot. Brick 1 copies a few by hand, brick 2 tries a loader on your laptop, and brick 9 tries the same from the cloud.

| Data | Source | Cost | Watch out for |
| --- | --- | --- | --- |
| Prices, volume, delivery % | NSE daily price files (bhavcopy) | Free | Not adjusted for splits. The format changed on [8 July 2024](https://pypi.org/project/nse/), so history needs two parsers |
| Splits, bonuses, board meetings, announcements | NSE's daily "PR" zip on the same server | Free | Announcements are headlines, not the full filing |
| Surveillance flags (ASM, GSM, ESM) | NSE's REG1\_IND file | Free | A share can be added overnight |
| Full filings (PDF) | NSE or BSE announcement pages | Free, unofficial | NSE's main site has a history of [blocking cloud servers](https://forum.unofficed.com/t/update-nsepython-not-working-in-aws-google-cloud-and-webservers/670) |
| Annual reports, call transcripts | Company and exchange sites | Free | PDFs with tables and scans, which brick 12 has to handle |
| Benchmark levels | NSE Indices | Free | Use total-return series, which include dividends |
| Overnight news | The LLM's web search | $10 per 1,000 searches | Only for shortlisted shares and holdings |

The archive server [works from cloud machines](https://pypi.org/project/nse-archives/), according to an open-source loader built on it.

Two rules keep the backtest honest:

- **Use the universe as it stood on each date.** Today's Nifty 500 list holds only the survivors. The old daily files include every share traded that day, delisted ones too, so ranking by traded value on each date removes that bias.
- **Record when each fact became known.** Filings carry a published time and a fetched time. The backtest reads only what was published before the decision.

## UI, emails and data model

The email tells you what to do, one tap logs what you did, and the UI shows whether it is working.

### Email

Names and numbers below are made up. The buttons open the UI with the trade filled in, so you only add the price and quantity.

```
Subject: Tomorrow: 1 buy, 1 hold

BUY   EXAMPLE LTD    12 shares, pay no more than 408 (about 4,800 in all)
      Place a GTT sell at 370. If it hits, you lose about 360 plus 46 in charges.
      Why: 50-day high on 1.9x volume, rank 14 of 500, market check 2 of 2.
      Filings: order book up 18% [1]. No auditor or pledge flags in 90 days [2].
      [I bought this]   [Skip]

HOLD  SAMPLE CO      9 shares, up 6.1%
      Raise the GTT from 498 to 512.
```

A quiet day still sends a one-line email, so silence always means something broke.

### Screens

| Screen | Shows | You can |
| --- | --- | --- |
| Today | Calls with reason, size and stop | Mark bought, sold or skipped, with a reason |
| Positions | Holdings, current stop, days held, gain in rupees | Log a full or partial sale |
| Performance | Four lines: the rules, the analyst's own picks, your real trades, Nifty 500 | See whether the analyst or your own overrides beat the rules |
| Journal | Closed trades with entry and exit reasons, charges and tax type | Export for tax filing |
| Ask (brick 14) | Answers about any company, with quotes and links | Rate the answer, which becomes eval data |
| Health | Last runs, failed checks, AI spend | Re-run a day |

### Tables

| Table | Holds | Arrives in brick |
| --- | --- | --- |
| `filings`, `facts` | Filing text with published and fetched times, and the typed record with quotes | 2 |
| `labels`, `eval_runs` | Your marked answers, and every score by prompt and model | 3 |
| `llm_runs` | Model, prompt version, answer, tokens, cost, delay. Append-only | 4 |
| `prices`, `corporate_actions` | Raw daily prices, volume, splits and bonuses. Raw values are never overwritten | 6 |
| `calls` | Buy, sell, hold or blocked, with reason, size, stop and rule version. Append-only | 9 |
| `job_runs` | Start, end, status, failed checks | 9 |
| `equity_daily` | Daily value of the rules, the analyst's picks, your trades and the index | 10 |
| `trades`, `positions` | Your Groww fills, and the holdings worked out from them | 11 |
| `feedback` | Your thumbs up or down on each explanation and answer | 11 |
| `passages` | Pieces of filings, then their vectors in pgvector | 12, 13 |
| `agent_runs` | Each agent's steps, tool calls and saved state | 17, 18 |

## When real money goes in

The bricks continue whatever the rules do. Three checks decide only whether the ₹10,000 follows them.

| Check | Pass mark |
| --- | --- |
| Backtest (brick 8) | After Groww's charges, ahead of the Nifty 500 total return, and better than 95% of 1,000 runs that buy at random with the same exits |
| Paper trading (from brick 10) | Four weeks of emails. Every call can be rebuilt from stored inputs, and no exit was missed |
| Personal-dealing rules | Checked and cleared |

If the backtest fails, stay on paper. Every AI brick still works, and you have lost nothing.

Real results will not prove much either way. Two positions held about three months give around seven closed trades a year, and telling skill from luck takes around 100.

Build the rules on 2010 to 2018, choose between variants on 2019 to 2022, then run once on 2023 to 2026.

The backtest follows three rules:

- Buy at the next morning's price plus slippage, never at the close that gave the signal.
- Charge real trading costs, report results before and after tax, and assume no fill when a share is locked at its daily price limit.
- Log every variant tried. The best of 50 tries looks good by luck alone.

## Stack and cost

Python throughout, on free tiers. A library arrives only after you have written its core by hand.

| Layer | Choice | Arrives in brick |
| --- | --- | --- |
| AI calls | `httpx`, then the OpenAI SDK, then LiteLLM as the gateway | 1, 4 |
| Storage | Postgres, then Parquet files for price history, then pgvector for search | 2, 6, 13 |
| Rules and backtest | Your own small daily engine on Polars | 7, 8 |
| Schedule and email | Azure Logic App timer, GitHub Actions and Gmail sender | 9, 10 |
| UI | Streamlit on Azure Container Apps, behind Google sign-in | 11 |
| PDF parsing | `pdfplumber` for text and tables, a vision model for scans | 12 |
| RAG framework | LangChain, to compare with your own version | 14 |
| Agent framework | LangGraph, with Langfuse or Phoenix for traces | 18 |
| Tool server | The MCP Python SDK | 22 |
| Local model | Ollama with a small open model at 4-bit | 23 |

The monthly cost is the AI budget of about ₹2,000. Market data is free, and Postgres, hosting and scheduling should fit free tiers (limits not re-checked for this draft).

Positions and trades live only in the database, never in this repo. Keys live in `.env` on the laptop and in Azure Key Vault in the cloud. Every package is pinned by `uv.lock`.

## Risks

The likeliest failure is stopping halfway through the bricks. Losing the ₹10,000 comes a distant second.

| Risk | Guard |
| --- | --- |
| The coding agent writes the parts you meant to learn | The `byhand/` folder, and explaining each brick back |
| Many bricks started, few finished | No brick starts before the last one is done. Every stage ends with something that works |
| Rules fitted to the past | One untouched test period, a random-buying comparison, a log of every variant |
| Bad data: an unadjusted split looks like a 50% crash | Any one-day move above 25% with no corporate action freezes that share and shows in the email |
| A price opens below the stop, so the loss is bigger than planned | Two positions at most, and no buying just before results |
| A leaked key or a hijacked package | A small budget on the API key, keys in Key Vault, exact package versions |
| NSE moves or blocks its files | Raw files are kept, row counts are checked, BSE is the second source |
