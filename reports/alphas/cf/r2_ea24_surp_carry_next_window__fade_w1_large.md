# r2_ea24_surp_carry_next_window__fade_w1_large

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; minus EA1's SZ in W(1) (mostly the reaction rows), more liquid half (63-session dollar volume rank through t-1): the next reaction reverses the last surprise (Milian 2015).

Family EA, catalogue idea EA24; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.54 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.54 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 151% / 18% / 24% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.43 |
| IC t-stat (Newey-West, 10 lags) | -0.44 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | -0.0074 / -0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / 0.10% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 48% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.26 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.11 | -0.52 |
| residual Sharpe after momentum and reversal | 0.54 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.27 |
| rank IC x 100 | -0.07 | -0.07 |
| IC t-stat | -0.44 | -0.50 |
| P&L t-stat, gross, unsmoothed | 0.15 | -0.81 |
| Sharpe, gross, best-net half-life | 0.50 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.50 | **0.54** | -0.06 | -0.03 | 0.02 |
| unsmoothed (h0) | 0.11 | 0.09 | 0.12 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | 0.20 | -0.09 | 0.09 | 0.15 | -0.08 | 0.11 | 0.03 | -0.12 | 0.01 | 0.13 | -0.27 | 0.06 | -0.09 | 0.22 | 0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | 0.11 | -5.07% | 6.08% | 48.2% |
| 2 | -1.31 | -0.87 | -9.25% | 2.94% | 23.3% |
| 5 | -0.97 | -0.46 | -4.22% | 2.06% | 16.3% |
| 10 | -0.92 | -0.40 | -3.66% | 1.86% | 14.7% |
| 20 | -0.05 | 0.32 | -0.12% | 0.62% | 4.9% |
| 40 | 0.16 | 0.48 | 0.35% | 0.47% | 3.7% |
| 60 | 0.20 | 0.50 | 0.43% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.11 | -0.15 | -0.19 | -0.21 | -0.01 | 0.16 | -0.08 | -0.04 | -0.13 | -0.14 | -0.35 | -0.39 | -0.03 | -0.06 | 0.00 | -0.23 | -0.28 | -0.02 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.18 | -0.22 | -0.52 | 1.25 | 0.69 | -0.22 | -0.52 |
| 2023 | 0.03 | 1.26 | 0.96 | -1.15 | -1.82 | 1.26 | 0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.50

- Top 1% of name-days: 151% of the gross P&L (18% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.17% against 1.10%).
- Against the market: long side 1.04% a year (Sharpe 0.47), short side 0.10% (Sharpe 0.05; positive = its names lagged the market); long share 91%. Raw: long 1.95%, short -0.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.04 | 0.02 |
| mid | 76% | 0.84% | 0.56 | 0.36 |
| high | 23% | 0.26% | 0.15 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MSTR@2004-01-02 | MSTR | 0.354% | 32.0% | 501 |
| MARA@2014-07-28 | MARA | 0.331% | 30.0% | 266 |
| FTCH@2018-09-21 | FTCH | 0.296% | 26.8% | 318 |
| OMCL@2004-01-02 | OMCL | 0.252% | 22.9% | 501 |
| CVNA@2017-04-28 | CVNA | -0.250% | -22.6% | 481 |
| PLUG@2004-01-02 | PLUG | -0.234% | -21.2% | 482 |
| NVAX@2004-01-02 | NVAX | -0.233% | -21.1% | 501 |
| NVTA@2015-02-12 | NVTA | -0.229% | -20.8% | 104 |
| NVCR@2015-10-02 | NVCR | -0.217% | -19.7% | 501 |
| FTI@2004-01-02 | FTI | 0.195% | 17.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-08-04 | IPOB@2020-06-18 | OPEN | -0.00999 | -26.3% | 0.2629% | 12.0% |  |
| 2022-01-10 | ZNGA@2011-12-16 | ZNGA | 0.00638 | 40.7% | 0.2596% | 11.8% |  |
| 2022-03-18 | STNE@2018-10-25 | STNE | 0.00595 | 42.0% | 0.2502% | 11.4% |  |
| 2023-10-26 | CLS@2004-01-02 | CLS | -0.02353 | -10.4% | 0.2445% | 11.1% |  |
| 2022-11-04 | TWLO@2016-06-23 | TWLO | -0.00634 | -34.6% | 0.2193% | 10.0% |  |
| 2023-07-18 | MASI@2007-08-08 | MASI | -0.00951 | -20.0% | 0.1901% | 8.7% |  |
| 2023-06-06 | NVCR@2015-10-02 | NVCR | 0.00424 | -43.0% | -0.1824% | -8.3% |  |
| 2023-11-10 | PLUG@2004-01-02 | PLUG | 0.00440 | -40.5% | -0.1781% | -8.1% |  |
| 2022-11-08 | MSTR@2004-01-02 | MSTR | 0.00831 | -20.6% | -0.1707% | -7.8% |  |
| 2022-02-25 | EVBG@2016-09-16 | EVBG | -0.00490 | -33.9% | 0.1659% | 7.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: -120% of the gross P&L (21% of the absolute contributions); top 10 names: -67%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 1.45% against 1.10%).
- Against the market: long side 8.31% a year (Sharpe 1.02), short side -7.10% (Sharpe -0.90; positive = its names lagged the market); long share 684%. Raw: long 10.62%, short -9.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 643% | 7.08% | 1.02 | 0.13 |
| high | -543% | -5.98% | -0.71 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APP@2021-04-15 | APP | 3.921% | 356.5% | 8 |
| ESTC@2018-10-05 | ESTC | -1.533% | -139.4% | 22 |
| PSTG@2015-10-07 | PSTG | -1.404% | -127.6% | 22 |
| OKTA@2017-04-07 | OKTA | -1.401% | -127.4% | 15 |
| BBWI@2021-08-03 | BBWI | -1.356% | -123.3% | 7 |
| FIC@2004-01-02 | FICO | -1.316% | -119.6% | 16 |
| WDAY@2012-10-12 | WDAY | 1.255% | 114.0% | 16 |
| PLUG@2004-01-02 | PLUG | -1.216% | -110.6% | 22 |
| INTU@2004-01-02 | INTU | 1.163% | 105.8% | 13 |
| DELL@2018-12-28 | DELL | 1.151% | 104.6% | 21 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-08-10 | APP@2021-04-15 | APP | 0.10879 | 26.5% | 2.8816% | 131.8% |  |
| 2023-11-10 | PLUG@2004-01-02 | PLUG | 0.06964 | -40.5% | -2.8185% | -128.9% |  |
| 2023-05-11 | APP@2021-04-15 | APP | 0.11620 | 23.5% | 2.7337% | 125.0% |  |
| 2022-05-27 | DELL@2018-12-28 | DELL | 0.20336 | 12.9% | 2.6154% | 119.6% |  |
| 2022-11-10 | APP@2021-04-15 | APP | 0.12957 | 18.5% | 2.3952% | 109.5% |  |
| 2022-06-02 | NCNO@2020-07-14 | NCNO | 0.15437 | 14.6% | 2.2569% | 103.2% |  |
| 2023-12-07 | SMTC@2004-01-02 | SMTC | -0.13498 | 16.3% | -2.1985% | -100.5% |  |
| 2023-11-10 | DOCS@2021-06-24 | DOCS | -0.13418 | 16.2% | -2.1796% | -99.7% |  |
| 2022-08-10 | TTD@2016-09-21 | TTD | -0.05898 | 36.2% | -2.1362% | -97.7% |  |
| 2022-11-30 | WDAY@2012-10-12 | WDAY | 0.12171 | 17.2% | 2.0893% | 95.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.25 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **4,488**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
