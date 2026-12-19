# r2_an79_sr_confirmed_move

Large moves that analysts confirm continue, those they ignore revert (Benzinga analyst items): shock day d with |z[d]| = |ar[d]| / sigma[d] >= 2.5, s = sign(z[d]); conf = distinct brokers with a signed item (rating change, else target direction) equal to s minus those with -s, items known in d .. d+2; x = s min(conf, 5) / 2 if conf >= 2, x = -0.5 s if NB[d-1] >= 4 brokers and no item at all in d .. d+2; DECAY(x, d+3, 21) on the shocked line; gated z.

Family AN, catalogue idea AN79; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.96 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -37% / 14% / 25% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.71 |
| IC t-stat (Newey-West, 10 lags) | 2.32 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0080 / 2.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 15.7% |
| cost-model cost a year | 5.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.55% / 1.19% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 1.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 1.01 |
| residual Sharpe after momentum and reversal | 0.91 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 1.07 |
| rank IC x 100 | 0.35 | 0.54 |
| IC t-stat | 2.32 | 2.83 |
| P&L t-stat, gross, unsmoothed | 1.16 | 1.45 |
| Sharpe, gross, best-net half-life | 0.81 | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.33 |
| best-net half-life | 2 | 0 |
| style R² | 0.34 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.91** | 0.33 | 0.10 | 0.22 |
| unsmoothed (h0) | 0.93 | 0.91 | 0.33 | 0.10 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.12 | 0.14 | 0.08 | -0.06 | -0.29 | 0.47 | -0.05 | 0.11 | 0.16 | -0.23 | -0.09 | -0.02 | -0.04 | 0.18 | 0.34 | 0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.93 | 0.05% | 3.06% | 24.3% |
| 2 | 0.16 | 0.81 | 0.53% | 1.98% | 15.7% |
| 5 | 0.05 | 0.59 | 0.16% | 1.44% | 11.4% |
| 10 | -0.13 | 0.31 | -0.38% | 1.04% | 8.3% |
| 20 | -0.26 | 0.10 | -0.73% | 0.74% | 5.9% |
| 40 | -0.27 | 0.02 | -0.77% | 0.56% | 4.4% |
| 60 | -0.21 | 0.05 | -0.60% | 0.50% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.36 | 0.31 | 0.33 | 0.21 | 0.30 | 0.24 | 0.23 | 0.32 | 0.33 | 0.25 | 0.34 | 0.30 | 0.30 | 0.21 | 0.18 | 0.18 | 0.26 | 0.22 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.28 | 0.61 | -0.27 | 0.61 | -0.27 | 0.61 | -0.02 |
| 2023 | 0.41 | 1.29 | 0.33 | 1.29 | 0.33 | 1.02 | 0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: -37% of the gross P&L (14% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 3.40% against 3.36%).
- Against the market: long side 1.45% a year (Sharpe 0.48), short side 1.87% (Sharpe 0.55; positive = its names lagged the market); long share 44%. Raw: long 2.40%, short 0.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.41% | -0.23 | 0.19 |
| mid | 53% | 1.78% | 0.81 | 0.33 |
| high | 59% | 2.00% | 0.84 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTGX@2016-08-11 | PTGX | -0.547% | -16.3% | 135 |
| CHWY@2019-06-14 | CHWY | 0.349% | 10.4% | 176 |
| FRC@2010-12-09 |  | 0.343% | 10.2% | 109 |
| BLI@2004-01-02 | BIG | -0.299% | -8.9% | 156 |
| ACAD@2004-05-27 | ACAD | -0.271% | -8.1% | 187 |
| AFRM@2021-01-13 | AFRM | 0.270% | 8.0% | 146 |
| BCRX@2004-01-02 | BCRX | 0.265% | 7.9% | 138 |
| NVDA@2004-01-02 | NVDA | 0.254% | 7.5% | 119 |
| BBIO@2019-06-27 | BBIO | 0.240% | 7.2% | 198 |
| MSTR@2004-01-02 | MSTR | 0.240% | 7.1% | 134 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00804 | 68.5% | 0.5503% | 8.2% |  |
| 2022-04-26 | PTGX@2016-08-11 | PTGX | 0.01022 | -49.9% | -0.5105% | -7.6% |  |
| 2023-05-01 | FRC@2010-12-09 |  | -0.01409 | -30.0% | 0.4228% | 6.3% |  |
| 2022-12-16 | GOSS@2019-02-08 | GOSS | -0.01135 | 30.0% | -0.3404% | -5.1% |  |
| 2022-12-19 | GOSS@2019-02-08 | GOSS | -0.01327 | -25.6% | 0.3402% | 5.1% |  |
| 2022-02-28 | YNDX@2011-05-24 |  | 0.00546 | -55.0% | -0.3005% | -4.5% |  |
| 2022-12-28 | GOSS@2019-02-08 | GOSS | -0.02007 | 14.8% | -0.2965% | -4.4% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00322 | 87.5% | -0.2815% | -4.2% |  |
| 2023-03-20 | FRC@2010-12-09 | FRC | -0.00575 | -47.1% | 0.2707% | 4.1% |  |
| 2023-01-12 | SI@2019-11-07 | SI | -0.02089 | 12.9% | -0.2693% | -4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.06 | 0.69 |

## Trials

Trials in this window, every evaluation counted: **7,470**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
