# r2_xs23_ea_surprise_x_cgo__xlt_match_o50vs

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; own-scale SURP on releases whose sign matches OW38's main score only; held flat from a to a+50 (51 sessions: the drift window the event study shows), inverse-volatility sizing.

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.73 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.85 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -28% / 15% / 5% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.72 |
| IC t-stat (Newey-West, 10 lags) | 4.59 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0056 / 4.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.14% / 0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.63 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.75 | 0.63 |
| residual Sharpe after momentum and reversal | 0.73 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.73 |
| rank IC x 100 | 0.28 | 0.44 |
| IC t-stat | 4.59 | 5.62 |
| P&L t-stat, gross, unsmoothed | 2.27 | 1.86 |
| Sharpe, gross, best-net half-life | 0.79 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.79 | **0.73** | 0.22 | -0.01 | 0.39 |
| unsmoothed (h0) | 0.75 | 0.68 | 0.19 | -0.01 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.14 | 0.02 | 0.04 | -0.04 | -0.04 | 0.56 | 0.01 | 0.30 | 0.14 | -0.36 | -0.29 | -0.12 | -0.17 | 0.29 | 0.43 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.75 | -0.29% | 1.38% | 10.9% |
| 2 | -0.00 | 0.69 | -0.01% | 0.88% | 7.0% |
| 5 | 0.10 | 0.65 | 0.16% | 0.64% | 5.1% |
| 10 | 0.18 | 0.64 | 0.29% | 0.51% | 4.0% |
| 20 | 0.29 | 0.68 | 0.46% | 0.43% | 3.4% |
| 40 | 0.40 | 0.76 | 0.65% | 0.36% | 2.9% |
| 60 | 0.44 | 0.79 | 0.71% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.27 | 0.26 | 0.24 | 0.23 | 0.25 | 0.25 | 0.24 | 0.21 | 0.20 | 0.21 | 0.19 | 0.20 | 0.19 | 0.17 | 0.15 | 0.18 | 0.19 | 0.18 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.08 | -0.18 | -0.56 | -0.15 | -1.02 | -0.18 | -0.56 |
| 2014 | 0.10 | 1.37 | 0.85 | 0.97 | -0.47 | 1.37 | 0.85 |
| 2015 | 0.41 | 2.42 | 2.02 | 3.23 | 2.17 | 2.42 | 2.02 |
| 2016 | 0.18 | -1.36 | -1.73 | -1.04 | -2.05 | -1.36 | -1.73 |
| 2017 | 0.45 | 1.80 | 1.36 | 1.44 | 0.16 | 1.80 | 1.36 |
| 2018 | 0.29 | 1.98 | 1.53 | 1.14 | 0.08 | 1.98 | 1.53 |
| 2019 | -0.09 | -0.71 | -1.13 | -1.53 | -2.62 | -0.71 | -1.13 |
| 2020 | 0.24 | 0.11 | -0.16 | 0.35 | -0.34 | 0.11 | -0.16 |
| 2021 | 0.88 | 2.85 | 2.53 | 2.78 | 1.88 | 2.85 | 2.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.79

- Top 1% of name-days: -28% of the gross P&L (15% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.34% against 1.26%).
- Against the market: long side 1.14% a year (Sharpe 0.74), short side 0.10% (Sharpe 0.06; positive = its names lagged the market); long share 92%. Raw: long 7.43%, short -6.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.28% | 0.37 | 0.25 |
| mid | 46% | 0.57% | 0.70 | 0.27 |
| high | 32% | 0.41% | 0.48 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SCS@2004-01-02 | SCS | -0.086% | -6.8% | 2144 |
| PKE@2004-01-02 | PKE | -0.083% | -6.6% | 66 |
| MLHR@2004-01-02 | MLKN | 0.074% | 5.9% | 2144 |
| WOR@2004-01-02 | WOR | 0.056% | 4.4% | 2144 |
| SNX@2004-01-02 | SNX | 0.054% | 4.3% | 2144 |
| STMP@2004-01-02 |  | 0.054% | 4.3% | 1827 |
| ADM@2004-01-02 | ADM | -0.053% | -4.2% | 2144 |
| CMC@2004-01-02 | CMC | -0.053% | -4.2% | 2144 |
| CIEN@2004-01-02 | CIEN | 0.050% | 3.9% | 2144 |
| VEEV@2013-10-16 | VEEV | 0.050% | 3.9% | 1284 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00490 | 82.2% | -0.4023% | -3.2% |  |
| 2013-07-11 | CIEN@2004-01-02 | CIEN | 0.03299 | 10.2% | 0.3361% | 2.7% |  |
| 2013-07-05 | SCS@2004-01-02 | SCS | -0.12815 | 2.3% | -0.2895% | -2.3% |  |
| 2013-07-05 | MLHR@2004-01-02 | MLHR | 0.12815 | 2.0% | 0.2603% | 2.1% |  |
| 2013-07-01 | WOR@2004-01-02 | WOR | 0.06525 | 3.5% | 0.2284% | 1.8% |  |
| 2013-07-12 | SCS@2004-01-02 | SCS | -0.10840 | 2.0% | -0.2191% | -1.7% |  |
| 2013-07-01 | SCS@2004-01-02 | SCS | -0.12735 | 1.7% | -0.2184% | -1.7% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00271 | 80.4% | -0.2180% | -1.7% |  |
| 2013-07-11 | KBH@2004-01-02 | KBH | 0.03024 | 7.0% | 0.2128% | 1.7% |  |
| 2013-07-09 | KBH@2004-01-02 | KBH | 0.03188 | 6.7% | 0.2128% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.75

- Top 1% of name-days: -86% of the gross P&L (14% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.42% against 1.30%).
- Against the market: long side 1.29% a year (Sharpe 0.73), short side -0.01% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 7.59%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.09% | 0.10 | 0.24 |
| mid | 40% | 0.52% | 0.54 | 0.27 |
| high | 53% | 0.69% | 0.70 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PKE@2004-01-02 | PKE | -0.084% | -6.4% | 51 |
| ACAT@2004-01-02 | ACAT | -0.081% | -6.3% | 403 |
| SCS@2004-01-02 | SCS | -0.079% | -6.1% | 699 |
| MLHR@2004-01-02 | MLHR | 0.078% | 6.0% | 1052 |
| RE@2004-01-02 | RE | 0.054% | 4.2% | 1122 |
| CIEN@2004-01-02 | CIEN | 0.053% | 4.1% | 969 |
| MAKO@2008-02-14 | MAKO | -0.050% | -3.8% | 51 |
| TSLA@2010-06-29 | TSLA | -0.050% | -3.8% | 1118 |
| VEEV@2013-10-16 | VEEV | 0.046% | 3.6% | 785 |
| CLVS@2011-11-16 | CLVS | 0.046% | 3.5% | 549 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-01-25 | ACAT@2004-01-02 | ACAT | -0.01058 | 41.7% | -0.4412% | -3.4% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00487 | 82.2% | -0.4007% | -3.1% |  |
| 2013-07-11 | CIEN@2004-01-02 | CIEN | 0.03109 | 10.2% | 0.3167% | 2.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00255 | 120.1% | -0.3068% | -2.4% |  |
| 2013-07-05 | SCS@2004-01-02 | SCS | -0.11813 | 2.3% | -0.2668% | -2.1% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00331 | 80.4% | -0.2659% | -2.0% |  |
| 2013-07-30 | POT@2004-01-02 | POT | -0.01578 | -16.5% | 0.2611% | 2.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00260 | 92.6% | 0.2406% | 1.9% |  |
| 2013-07-05 | MLHR@2004-01-02 | MLHR | 0.11813 | 2.0% | 0.2400% | 1.8% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00333 | -69.6% | 0.2318% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.31 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **60,440**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
