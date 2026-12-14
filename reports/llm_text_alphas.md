# LLM filing-text alphas (in-sample 2012-2019)

Four ideas from the research catalogue need a reader rather than a word count. A small LLM read the SEC filing text and returned structured answers; each answer became an event score. The pipeline is in `veyra/llm.py`, the tasks in `veyra/sec/text_llm.py` and the alphas in `research/alphas/dx/tx_llm.py`.

**Result: none of the four is worth keeping.** Three are dead (gross Sharpe below zero in most or all cells) and one is weak. None enters the strategy library.

## The four ideas

| alpha | idea | what the LLM read | signal |
|---|---|---|---|
| dx_llm_moving_targets | TX7 | opening 600 words of this earnings release and the one a year earlier | minus the share of last year's headline metrics that this release dropped |
| dx_llm_rf_specific | TX11 | 10-K Item 1A paragraphs that are new this year (3-gram Jaccard < 0.5 to every paragraph of last year's section) | minus log(1 + number of new risks that are specific to the firm and have already happened) |
| dx_llm_capex_plan | TX9 | 10-K/10-Q passages that mention capital expenditure or buybacks | minus the stated capex plan (large cut -2 ... large increase +2) |
| dx_llm_buyback_plan | CA2 | same passages | plus the stated buyback plan |

Each idea was a 6-cell grid: 3 holding periods x rank/z-score. The verdict comes from the median gross unsmoothed Sharpe across the cells (`grid.table`).

## Verdicts

| alpha | gross Sharpe, median (min, max) of 6 cells | P&L t | best net Sharpe (5 bps) | verdict |
|---|---|---|---|---|
| dx_llm_buyback_plan | 0.17 (0.08, 0.24) | 0.47 | -0.29 | weak |
| dx_llm_capex_plan | -0.03 (-0.13, 0.14) | -0.36 | -0.45 | dead |
| dx_llm_rf_specific | -0.44 (-0.70, -0.24) | -1.29 | -0.77 | dead |
| dx_llm_moving_targets | -0.45 (-0.73, -0.26) | -1.85 | -0.95 | dead |

**Two ideas point the wrong way in every cell.** Companies that drop last year's headline metrics, and companies that disclose new firm-specific risks that have already happened, did slightly *better* than their peers, not worse. Neither is significant (P&L t of -1.85 and -1.29), and flipping a sign after seeing the result would be a data-mined choice. So neither is flipped and added. If one is ever revisited, it should be as a fresh hypothesis with its own grid.

None of the four is redundant with the library: the highest correlation with an existing alpha is 0.32. The ideas are new, but they do not pay.

## Model, cost and quality

- **Model.** DeepSeek V4.1 Flash, pinned version `deepseek/deepseek-v4.1-flash-1017`, through OpenRouter.
  - The provider is pinned to DeepInfra at fp8, with fallbacks off and reasoning off.
  - Replies follow a strict JSON schema; every reply is cached by (task, prompt version, model).
- **Units and cost.** 2012-2021, all parsed:

  | task | units scored | unparsed | cost |
  |---|---|---|---|
  | release | 64,184 | 6 | $12.89 |
  | plans | 59,839 | 0 | $6.84 |
  | risk_new | 22,361 batches of up to 20 paragraphs | 0 | $5.88 |

  The ledger total including the pilots is $26.16.
- **Agreement with a stronger model.** On a 2015 pilot of 200 units per task, the answers were compared with Claude Haiku 5.5:

  | task | what was compared | agreement |
  |---|---|---|
  | release | any metric dropped | 0.85 |
  | release | dropped-share correlation | 0.73 |
  | risk_new | "specific" flag | 0.86 |
  | risk_new | "happened" flag | 0.92 |
  | risk_new | filing-level count correlation | 0.83 |
  | plans | capex direction | 0.82 |
  | plans | buyback direction | 0.79 |

  Measurement noise is real but not large enough to hide a strong effect. The weak results are about the ideas, not the reader.

## Look-ahead caveat

The model's training data very likely includes these filings and the later news about the companies, so it may know what happened to the stocks. The defences were light anonymisation plus a "judge only what the text says, never the stock" instruction:

- Masked: tickers, EDGAR and listing names, the reviewed news-alias lists (brands, executives, misspellings), and URLs.
- Masking a single-word company name that is also an English word only when it is capitalised.

A recognition probe (masked text: "which company is this?") shows how far this goes:

| text | identified |
|---|---|
| earnings releases, masked | 39 of 40 |
| earnings releases, masked and with numbers removed | 38 of 40 |
| risk factors, masked | 21 of 40 |
| plan passages, masked | 25 of 40 |
| earnings releases, unmasked (control) | 39 of 40 |

Masking does not hide an earnings release from this model. Any positive result from these features would therefore have needed to be treated as possibly memory-assisted. Since all four failed, the caveat cannot have flattered them.

## Coverage after 2021

The filing text is available through 2026, but none of these features is used by a strategy, so they will not be extended to 2022+. The ~$13 approved for 2022+ LLM filing scoring is no longer needed for these four.
