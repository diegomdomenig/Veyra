# r2_fq90_profit_threshold_cross__fcf_n4

Free-cash-flow crossing, streak 4 (at least 3 observed).

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 91% / 27% / 104% |
| rank IC (1 session ahead), mean | -0.0040 |
| IC information ratio, annualised | -0.85 |
| IC t-stat (Newey-West, 10 lags) | -1.23 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0025 / 0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.73 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 0.69% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.52 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.52 | 0.51 |
| residual Sharpe after momentum and reversal | 0.46 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.47 |
| rank IC x 100 | -0.40 | -0.20 |
| IC t-stat | -1.23 | -0.70 |
| P&L t-stat, gross, unsmoothed | 0.73 | 0.70 |
| Sharpe, gross, best-net half-life | 0.49 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.29 |
| best-net half-life | 5 | 5 |
| style R² | 0.25 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.46** | 0.20 | 0.03 | 0.15 |
| unsmoothed (h0) | 0.52 | 0.46 | 0.20 | 0.03 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.03 | 0.15 | 0.06 | 0.01 | 0.03 | 0.34 | -0.01 | -0.10 | 0.01 | -0.11 | -0.23 | -0.08 | -0.19 | 0.19 | 0.25 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.52 | 0.52% | 0.62% | 5.0% |
| 2 | 0.21 | 0.49 | 0.54% | 0.52% | 4.1% |
| 5 | 0.21 | 0.49 | 0.56% | 0.47% | 3.8% |
| 10 | 0.19 | 0.45 | 0.48% | 0.44% | 3.5% |
| 20 | 0.14 | 0.41 | 0.36% | 0.41% | 3.3% |
| 40 | 0.04 | 0.32 | 0.10% | 0.38% | 3.0% |
| 60 | -0.11 | 0.17 | -0.24% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.40 | -0.42 | -0.45 | -0.42 | -0.41 | -0.42 | -0.37 | -0.33 | -0.37 | -0.35 | -0.34 | -0.38 | -0.38 | -0.39 | -0.38 | -0.38 | -0.34 | -0.40 | -0.42 | -0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.04 | -0.61 | -0.98 | -0.61 | -0.98 | -0.68 | -1.00 |
| 2023 | -0.83 | 1.47 | 1.17 | 1.47 | 1.17 | 1.42 | 1.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: 91% of the gross P&L (27% of the absolute contributions); top 10 names: 104%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.21% against 1.39%).
- Against the market: long side 0.37% a year (Sharpe 0.19), short side 1.01% (Sharpe 0.40; positive = its names lagged the market); long share 27%. Raw: long 1.26%, short 0.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.19% | -0.11 | 0.41 |
| mid | 54% | 0.75% | 0.54 | 0.32 |
| high | 60% | 0.84% | 0.63 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMCI@2007-03-29 | SMCI | 0.407% | 29.2% | 376 |
| AVYA@2018-01-17 | AVYA | 0.352% | 25.3% | 104 |
| EGRX@2014-02-12 | EGRX | 0.344% | 24.7% | 501 |
| NVCR@2015-10-02 | NVCR | 0.341% | 24.5% | 501 |
| COIN@2021-04-14 | COIN | 0.329% | 23.7% | 438 |
| USM@2004-01-02 | USM | -0.320% | -23.0% | 501 |
| PRSC@2004-01-02 | MODV | 0.258% | 18.6% | 501 |
| RNG@2013-09-27 | RNG | -0.257% | -18.5% | 501 |
| ALEC@2019-02-07 | ALEC | -0.245% | -17.6% | 501 |
| DMYT@2020-04-23 | RSI | 0.240% | 17.3% | 125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-08-04 | USM@2004-01-02 | USM | -0.00487 | 92.9% | -0.4523% | -16.3% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | 0.00557 | 50.6% | 0.2819% | 10.2% |  |
| 2023-11-24 | IRBT@2005-11-09 | IRBT | 0.00628 | 39.1% | 0.2453% | 8.9% |  |
| 2023-06-06 | NVCR@2015-10-02 | NVCR | -0.00506 | -43.0% | 0.2176% | 7.9% |  |
| 2023-11-09 | EGRX@2014-02-12 | EGRX | -0.00695 | -30.4% | 0.2110% | 7.6% |  |
| 2022-02-09 | NEWR@2014-12-12 | NEWR | -0.00733 | -28.3% | 0.2078% | 7.5% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | 0.00420 | 49.2% | 0.2066% | 7.5% |  |
| 2022-04-28 | TDOC@2015-07-01 | TDOC | 0.00498 | -40.2% | -0.2001% | -7.2% |  |
| 2023-03-13 | WAL@2005-06-30 | WAL | 0.00422 | -47.1% | -0.1986% | -7.2% |  |
| 2023-11-29 | EGRX@2014-02-12 | EGRX | -0.00600 | -31.0% | 0.1859% | 6.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | -0.23 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **7,148**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
