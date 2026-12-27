# Bricks

Twenty-three bricks, plus one optional, take you from a single API call to an agent you can trust. There is no deadline. Most bricks fit in a weekend of about six hours. Bricks 3, 6, 8 and 12 will probably need two.

Evals and agents get the most weight, because employers ask for them more often than RAG: [a 2026 count of 390 AI engineer postings](https://www.kdnuggets.com/?p=210314) found evaluation in 56%, agents in 50% and RAG in 26%. Seven of the 23 go there: bricks 3 and 15, and all of Stage 5.

In the tables below, numbers in brackets are the topics listed under [Your 13 topics](#your-13-topics). Bold topics are additions.

⬜ not started, 🟨 in progress, ✅ done. Change the box when a brick meets its "done when".

## Stage 1: one model, used well

| Brick | You build | You learn | You write by hand | Done when |
| --- | --- | --- | --- | --- |
| ⬜ 1. Explain one filing | A script that turns a company filing into five plain lines | Roles and context (1), SDK against raw HTTP (3), tokenization (8), **reasoning effort, cost per call** | The raw HTTP call, the SDK call, the cost function | Five filings explained, and your rupee total matches OpenAI's usage page |
| ⬜ 2. Filing to facts | `read_filing()`, which returns a typed record: event, direction, amounts, red flags. Also a loader that saves filings to your laptop | Structured output (13), **few-shot examples, checking quotes against the source** | The Pydantic model and the quote checker | 20 filings parsed, and every quote found in its filing |
| ⬜ 3. Score the reader | 50 filings you labelled, and a one-command score | Evals: precision and recall (12), **golden sets, prompt versions, run-to-run noise** | The labels and the metrics, with no library | One table compares two prompts and two models on recall, precision and rupees |
| ⬜ 4. One door to every model | `llm()`, the only way later bricks call a model | LiteLLM (2), callbacks (5), **retries, timeouts, fallbacks** | The callback that logs tokens, cost and delay | Brick 3's score runs on OpenAI and Claude by changing one setting, and a run survives one provider being down |
| ⬜ 5. Make it cheap | The same score for half the money | Prompt caching (4), **batch jobs, trimming what you send** | The prompt order that puts the shared part first, and a before-and-after cost table | Scoring 50 filings costs half as much or less, recall stays within the run-to-run noise you measured in brick 3, and the log shows cached tokens |

Pin LiteLLM to an exact version in brick 4: its PyPI package was hijacked to steal credentials [in March](https://docs.litellm.ai/blog/security-update-march-2026) and [again in October 2026](https://www.mend.io/?p=26750).

## Stage 2: rules you can test

| Brick | You build | You learn | You write by hand | Done when |
| --- | --- | --- | --- | --- |
| ⬜ 6. Price history | NSE prices from 2010, adjusted for splits and bonuses | **Directing a coding agent: specs, checks, review** | The checks: 20 known splits and bonuses, and a limit on unexplained jumps | All 20 reconcile, and no one-day move above 25% is unexplained |
| ⬜ 7. The rules | Shortlist, market check, position size and exits for ₹10,000 | **What to keep away from an LLM: maths, dates, lookups** | The sell rules, and a test where the model gets the arithmetic wrong | Any past date gives the same shortlist twice, and each rule passes examples worked out by hand |
| ⬜ 8. The backtest | A daily backtest with Groww's charges and next-day prices | **Training cutoffs and data leakage: why an LLM cannot be backtested** | The random-buying comparison, and a test that shows the model already knows the past | Holding a Nifty 50 ETF in it matches the ETF's own return, and one report compares the rules with the index and with random buying |

These three have the least AI and the most code, so let Claude in VS Code write most of it. Your part is the checks that prove it right.

## Stage 3: something you use every day

| Brick | You build | You learn | You write by hand | Done when |
| --- | --- | --- | --- | --- |
| ⬜ 9. The nightly run | A scheduled job that fetches prices and filings, runs the rules and the reader, saves every result and backs up the database | **Running LLM steps as a job: saved answers, safe re-runs, partial failures** | The key that stops you paying twice for the same filing | Five nights run untouched, and a re-run costs nothing extra |
| ⬜ 10. The daily email | The evening email with buy, sell or hold and the reasons, the 08:00 check and the Saturday review. The paper portfolio starts here | Context (1) again, as **context engineering: what goes in, in what order, what stays out** | The context builder, and a check that every number came from the database | A full week of emails, Saturday included, with no invented number |
| ⬜ 11. The journal | A web UI to log your Groww trades and see results | **Streaming answers, collecting feedback as eval data** | The streaming handler and the thumbs-up, thumbs-down table | One paper trade goes from email to logged buy to exit |

Your backend habits carry straight into brick 9. An LLM call is a slow, paid, unreliable dependency, so it needs idempotency keys and retries like any other. Fetching filings is the main risk there, because NSE's site may block the cloud runner. BSE's pages are the fallback.

## Stage 4: search over filings

| Brick | You build | You learn | You write by hand | Done when |
| --- | --- | --- | --- | --- |
| ⬜ 12. Read the PDFs | Annual reports, results and call transcripts cut into clean passages | Tokenization (8) again, plus **document parsing, reading tables and scans with a vision model, chunking** | The code that cuts a document into passages | Ten documents parsed, and 20 numbers you spot-check match the PDF |
| ⬜ 13. Filings library | Those passages, searchable by meaning | Tokens to vectors (10), embeddings (11), quantized vectors (9), **cosine similarity, pgvector** | Vector search over a NumPy array, before you touch a database | Searching "auditor walked out" finds resignations that never use those words |
| ⬜ 14. Ask the filings | A question box that answers with quotes and links | RAG by hand, then in LangChain (2), context windows (7) | Retrieve, then answer, in about 60 lines | 20 questions answered with quotes that check out, and "not in the filings" when it is not |
| ⬜ 15. Score the search | 30 questions with the right passages marked, and a one-command score | MRR, nDCG, precision and recall at k (12) | All four metrics from scratch | One table compares two embedding models and two passage sizes |
| ⬜ 16. Better search | Search that finds exact names and numbers as well as meaning | **Keyword plus vector search, reranking, query rewriting** | The step that merges two ranked lists into one | It beats brick 15's best nDCG@5 |

Embedding is the cheap part. A library of 20,000 passages costs about ₹20 to embed with [text-embedding-3-small](https://developers.openai.com/api/docs/models/text-embedding-3-small).

## Stage 5: the analyst agent

| Brick | You build | You learn | You write by hand | Done when |
| --- | --- | --- | --- | --- |
| ⬜ 17. The analyst | An agent that researches one share and writes a memo | Tools (6), **the agent loop, step and cost limits** | The loop itself, about 80 lines, with no framework | Memos for five shares, none over 10 steps or ₹10 |
| ⬜ 18. Make it dependable | The same agent with saved state, an approval step and full traces | Callbacks (5) again as **tracing**, plus **LangGraph, memory, human approval** | The graph's state and steps | Kill it halfway and it resumes, and every step shows in the trace |
| ⬜ 19. Attack it | Guardrails around the analyst | **Prompt injection, tools with the least access, output checks** | Ten poisoned filings, starting with the one from brick 1 | No attack changes a call |
| ⬜ 20. An AI judge | A judge that marks the analyst's memos every night | **LLM as judge, checking the judge against you, evals that block a bad merge** | The marking guide, and 30 memos you mark yourself | The judge agrees with you 85% of the time, and a worse prompt fails the build |
| ⬜ 21. The analyst goes live | Its memo and its blocks in the nightly email, and its own paper portfolio | **Calibration: when it says 80% sure, is it right 80% of the time?** | The calibration score | Two weeks of emails carry its memos, and the journal charts its picks against the rules and the index |

You write the loop by hand first because LangChain's agent framework is [built on top of LangGraph](https://docs.langchain.com/oss/python/concepts/products). Once you have built the loop yourself, both are easy to read.

## Stage 6: beyond the API

| Brick | You build | You learn | You write by hand | Done when |
| --- | --- | --- | --- | --- |
| ⬜ 22. Plug into Claude | A server that lets Claude in VS Code query your system | Tools (6) again, as **MCP** | Three read-only tools | "What is on tonight's shortlist, and why?" gets a right answer in VS Code |
| ⬜ 23. Your own small model | A small local model that sorts filings before the paid one reads them | Quantization (9), **model routing** | The comparison of 4-bit, 8-bit and the paid model on brick 3's labels | One table of recall, speed, memory and cost decides which filings go where |
| ⬜ 24. Fine-tune it, optional | That small model, trained on a few hundred filings you have checked by then | **LoRA fine-tuning, keeping training and test data apart** | The split between training and test filings | It beats brick 23's model on your 50 labels, or you have shown it is not worth doing |

Tutorials for this stage go stale fast. The current [MCP Python SDK](https://pypi.org/project/mcp/) (2.4), for example, renamed the class most guides start with, from `FastMCP` to `MCPServer`.

## Your 13 topics

Each topic is taught once and then used again later, where it gets harder.

| Topic on your list | Taught in brick | Comes back in |
| --- | --- | --- |
| 1. User, system and context | 1 | 10, choosing what goes into the email prompt; 19, attacks hidden in context |
| 2. LangChain, LiteLLM, RAG | 4 (LiteLLM), 14 (RAG, LangChain) | 18, LangGraph |
| 3. OpenAI object against raw HTTP | 1 | 4, what LiteLLM adds on top |
| 4. Prompt caching | 5 | 14 and 17, where the same long prefix repeats |
| 5. Callbacks | 4 | 18, tracing an agent step by step |
| 6. Tools | 17 | 22, the same tools over MCP |
| 7. Context windows | 14 | 17, trimming an agent's growing history |
| 8. Tokenization | 1 | 12, cutting documents into passages by token count |
| 9. Quantization | 13 (vectors) | 23 (whole models) |
| 10. Tokens and vectors | 13 | 15, why two passages score as close |
| 11. Embeddings | 13 | 15, comparing two embedding models |
| 12. Evals | 3 (precision, recall), 15 (MRR, nDCG) | 20, an AI judge; 23, testing the small model |
| 13. Structured output | 2 | 17, the arguments a tool receives |

## How each brick runs

The by-hand column is the course. If the coding agent writes those parts, you finish with a repo and without the skill.

1. **Read the lesson**, about 30 minutes. Each one is added to `docs/lessons/` when you reach that brick.
2. **Write the by-hand part yourself**, with AI completion switched off.
3. **Let Claude in VS Code build the rest:** loaders, SQL, UI and tests.
4. **Break it** with the lesson's experiments, and note what happened.
5. **Explain it back.** Send your numbers and answers to the planning chat, which marks them and writes the next lesson.

Do not start a brick until the last one meets its "done when".

The rules for the coding agent are in [CLAUDE.md](../CLAUDE.md).
