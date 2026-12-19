# r2_in35_no_sell_into_strength__vs_qw

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.5 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; traded only among names meeting (i)-(iii) (at most 40 sessions of a run): +1 if no such sale is known since the window opened (the WINSTART session), -1 if one is.

Family IN, catalogue idea IN35; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.49 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.45 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 130% / 20% / 181% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.08 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.47 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.95% |
| daily turnover | 5.8% |
| cost-model cost a year | 2.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.80% / 3.96% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 46% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.33.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.50 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.28 | 0.50 |
| residual Sharpe after momentum and reversal | 0.49 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.47 |
| rank IC x 100 | -0.01 | 0.04 |
| IC t-stat | -0.08 | 0.35 |
| P&L t-stat, gross, unsmoothed | 0.47 | 0.83 |
| Sharpe, gross, best-net half-life | 0.48 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.05 |
| best-net half-life | 20 | 2 |
| style R² | 0.06 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.48 | **0.49** | -0.04 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.28 | 0.29 | -0.04 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.13 | -0.07 | -0.05 | 0.12 | 0.03 | 0.01 | 0.05 | 0.04 | -0.06 | -0.06 | -0.05 | 0.03 | -0.04 | 0.02 | 0.06 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | 0.28 | -2.71% | 4.28% | 34.0% |
| 2 | 0.15 | 0.48 | 0.94% | 2.05% | 16.3% |
| 5 | -0.20 | 0.13 | -1.02% | 1.52% | 12.1% |
| 10 | -0.60 | -0.31 | -2.94% | 1.24% | 9.9% |
| 20 | 0.24 | 0.48 | 0.95% | 0.73% | 5.8% |
| 40 | -0.80 | -0.55 | -2.21% | 0.46% | 3.6% |
| 60 | -0.76 | -0.50 | -1.94% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.01 | 0.07 | 0.13 | 0.19 | 0.15 | 0.17 | 0.03 | -0.07 | -0.21 | 0.02 | -0.13 | -0.25 | -0.18 | -0.04 | 0.03 | -0.00 | -0.05 | -0.19 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.13 | 0.51 | -0.04 | 0.32 | -0.89 | -0.07 | -0.36 |
| 2023 | -0.22 | 0.50 | 0.26 | 0.28 | -0.23 | 0.85 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.48

- Top 1% of name-days: 130% of the gross P&L (20% of the absolute contributions); top 10 names: 181%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 2.75% against 3.13%).
- Against the market: long side -3.26% a year (Sharpe -0.63), short side 6.79% (Sharpe 1.00; positive = its names lagged the market); long share -92%. Raw: long -1.82%, short 4.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -98% | -3.06% | -1.31 | 0.14 |
| mid | 198% | 6.20% | 1.11 | 0.16 |
| high | -0% | -0.01% | -0.00 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RVMD@2020-02-13 | RVMD | 4.681% | 149.6% | 19 |
| INSM@2004-01-02 | INSM | -1.237% | -39.5% | 62 |
| NVDA@2004-01-02 | NVDA | -1.143% | -36.5% | 78 |
| BR.Tw@2007-03-22 | BR | 0.848% | 27.1% | 80 |
| WING@2015-06-12 | WING | 0.728% | 23.3% | 46 |
| AVGO@2009-08-06 | AVGO | 0.679% | 21.7% | 55 |
| PNFP@2004-01-02 | PNFP | 0.649% | 20.7% | 8 |
| BL@2016-10-28 | BL | -0.642% | -20.5% | 16 |
| TRMB@2004-01-02 | TRMB | 0.563% | 18.0% | 63 |
| KO@2004-01-02 | KO | 0.543% | 17.3% | 83 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-10-23 | RVMD@2020-02-13 | RVMD | -0.17210 | -34.4% | 5.9160% | 95.1% |  |
| 2023-10-24 | RVMD@2020-02-13 | RVMD | -0.16565 | 14.5% | -2.4050% | -38.7% |  |
| 2023-05-25 | NVDA@2004-01-02 | NVDA | -0.06931 | 24.4% | -1.6891% | -27.1% |  |
| 2022-01-28 | FIC@2004-01-02 | FICO | 0.08247 | 16.6% | 1.3673% | 22.0% |  |
| 2023-08-28 | JBL@2004-01-02 | JBL | 0.13812 | 8.9% | 1.2243% | 19.7% |  |
| 2022-05-18 | KO@2004-01-02 | KO | -0.16856 | -7.0% | 1.1736% | 18.9% |  |
| 2023-10-19 | AMAT@2004-01-02 | AMAT | 0.21764 | -5.0% | -1.0801% | -17.4% |  |
| 2022-07-18 | BL@2016-10-28 | BL | 0.10264 | -10.4% | -1.0668% | -17.1% |  |
| 2023-10-27 | RVMD@2020-02-13 | RVMD | -0.15745 | -6.5% | 1.0281% | 16.5% |  |
| 2023-04-04 | AI@2020-12-09 | AI | -0.03785 | -26.3% | 0.9969% | 16.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -32% of the gross P&L (13% of the absolute contributions); top 10 names: 75%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 1.33% against 1.68%).
- Against the market: long side -2.62% a year (Sharpe -0.58), short side 4.60% (Sharpe 0.73; positive = its names lagged the market); long share -132%. Raw: long -4.09%, short 5.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -86% | -1.44% | -0.58 | 0.10 |
| mid | 204% | 3.44% | 0.68 | 0.11 |
| high | -18% | -0.31% | -0.11 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RVMD@2020-02-13 | RVMD | 2.485% | 147.7% | 6 |
| NVDA@2004-01-02 | NVDA | -1.105% | -65.7% | 28 |
| SPWRA@2008-09-30 | SPWR | -0.949% | -56.4% | 1 |
| KO@2004-01-02 | KO | 0.773% | 46.0% | 17 |
| ONNN@2004-01-02 | ON | 0.716% | 42.6% | 17 |
| CHCO@2004-01-02 | CHCO | -0.669% | -39.8% | 62 |
| WING@2015-06-12 | WING | 0.665% | 39.5% | 22 |
| SFBS@2014-05-14 | SFBS | -0.654% | -38.9% | 4 |
| BR.Tw@2007-03-22 | BR | 0.610% | 36.2% | 29 |
| BL@2016-10-28 | BL | -0.605% | -35.9% | 2 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-10-23 | RVMD@2020-02-13 | RVMD | -0.15989 | -34.4% | 5.4965% | 164.4% |  |
| 2023-10-24 | RVMD@2020-02-13 | RVMD | -0.15146 | 14.5% | -2.1991% | -65.8% |  |
| 2023-05-25 | NVDA@2004-01-02 | NVDA | -0.07994 | 24.4% | -1.9482% | -58.3% |  |
| 2022-09-29 | SPWRA@2008-09-30 | SPWR | 0.21936 | -8.6% | -1.8858% | -56.4% |  |
| 2022-05-18 | KO@2004-01-02 | KO | -0.16856 | -7.0% | 1.1736% | 35.1% |  |
| 2022-09-23 | AEHR@2004-01-02 | AEHR | -0.11424 | -10.3% | 1.1713% | 35.0% |  |
| 2023-08-28 | JBL@2004-01-02 | JBL | 0.12651 | 8.9% | 1.1214% | 33.5% |  |
| 2023-10-17 | RVMD@2020-02-13 | RVMD | -0.16538 | -5.9% | 0.9743% | 29.1% |  |
| 2023-03-31 | PEGA@2004-01-02 | PEGA | 0.14973 | 5.6% | 0.8445% | 25.3% |  |
| 2023-05-25 | AMAT@2004-01-02 | AMAT | 0.11761 | 7.2% | 0.8444% | 25.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.12 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **5,426**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
