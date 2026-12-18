# r2_ea4_rev_surp_z__sign_o63vs

EA4 sign only (revenue beat +1, miss -1) on own-scale releases, held 63 sessions, inverse-volatility sizing: is it the sign or the size?.

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.32 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.58 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -104% / 12% / -5% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.71 |
| IC t-stat (Newey-West, 10 lags) | 4.46 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.45 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.51 | 0.34 |
| residual Sharpe after momentum and reversal | 0.32 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.51 |
| rank IC x 100 | 0.36 | 0.39 |
| IC t-stat | 4.46 | 4.56 |
| P&L t-stat, gross, unsmoothed | 1.52 | 1.03 |
| Sharpe, gross, best-net half-life | 0.52 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.52 | **0.32** | 0.27 | 0.01 | 0.54 |
| unsmoothed (h0) | 0.51 | 0.39 | 0.20 | -0.01 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.12 | 0.19 | 0.08 | -0.06 | 0.09 | 0.66 | -0.04 | 0.41 | 0.12 | -0.39 | -0.33 | -0.28 | -0.27 | 0.43 | 0.60 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.51 | -0.22% | 0.68% | 5.4% |
| 2 | -0.17 | 0.37 | -0.22% | 0.50% | 3.9% |
| 5 | -0.15 | 0.33 | -0.21% | 0.44% | 3.5% |
| 10 | -0.10 | 0.34 | -0.14% | 0.41% | 3.2% |
| 20 | -0.01 | 0.39 | -0.02% | 0.38% | 3.0% |
| 40 | 0.11 | 0.46 | 0.18% | 0.35% | 2.7% |
| 60 | 0.19 | 0.52 | 0.32% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.34 | 0.32 | 0.32 | 0.32 | 0.33 | 0.33 | 0.33 | 0.32 | 0.32 | 0.31 | 0.30 | 0.29 | 0.30 | 0.27 | 0.26 | 0.26 | 0.26 | 0.25 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.38 | 0.09 | -0.31 | 1.29 | 0.61 | 0.09 | -0.31 |
| 2014 | 0.23 | 1.82 | 1.18 | 0.23 | -1.10 | 1.82 | 1.18 |
| 2015 | 0.65 | 1.42 | 1.02 | 2.06 | 1.26 | 1.42 | 1.02 |
| 2016 | -0.06 | -2.38 | -2.76 | -2.28 | -3.16 | -2.38 | -2.76 |
| 2017 | 0.39 | 1.98 | 1.54 | 1.78 | 0.81 | 1.98 | 1.54 |
| 2018 | 0.54 | 1.82 | 1.37 | 1.74 | 0.79 | 1.82 | 1.37 |
| 2019 | -0.23 | -0.87 | -1.24 | -0.61 | -1.35 | -0.87 | -1.24 |
| 2020 | 0.42 | 0.87 | 0.65 | 0.51 | 0.06 | 0.87 | 0.65 |
| 2021 | 0.91 | 1.04 | 0.72 | 0.47 | -0.18 | 1.04 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.52

- Top 1% of name-days: -104% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 0.96% against 0.87%).
- Against the market: long side 0.81% a year (Sharpe 0.54), short side 0.04% (Sharpe 0.03; positive = its names lagged the market); long share 95%. Raw: long 7.04%, short -6.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.03% | 0.04 | 0.25 |
| mid | 58% | 0.50% | 0.67 | 0.28 |
| high | 39% | 0.34% | 0.40 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IHS@2005-11-11 | INFO | -0.053% | -6.2% | 2149 |
| TIBX@2004-01-02 |  | -0.051% | -5.9% | 386 |
| ESL@2004-01-02 |  | -0.045% | -5.1% | 1459 |
| FDS@2004-01-02 | FDS | 0.044% | 5.1% | 2151 |
| ADSK@2004-01-02 | ADSK | 0.040% | 4.6% | 2154 |
| GME@2004-01-02 | GME | -0.039% | -4.5% | 1873 |
| SNX@2004-01-02 | SNX | 0.032% | 3.7% | 2144 |
| RHAT@2004-01-02 |  | 0.032% | 3.7% | 1539 |
| SONC@2004-01-02 |  | -0.032% | -3.6% | 1390 |
| MW@2004-01-02 | TLRD | 0.031% | 3.6% | 1585 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.08626 | 5.7% | 0.4911% | 5.7% |  |
| 2013-06-20 | FO@2004-01-02 | BEAM | 0.10761 | -3.3% | -0.3555% | -4.1% |  |
| 2013-07-11 | CIEN@2004-01-02 | CIEN | 0.03439 | 10.2% | 0.3503% | 4.0% |  |
| 2013-06-14 | ADSK@2004-01-02 | ADSK | -0.15050 | -2.2% | 0.3314% | 3.8% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | 0.09579 | -3.2% | -0.3024% | -3.5% |  |
| 2013-06-20 | ADSK@2004-01-02 | ADSK | -0.11034 | -2.7% | 0.2937% | 3.4% |  |
| 2013-06-21 | VRNT@2004-01-02 | VRNT | 0.09849 | 2.7% | 0.2671% | 3.1% |  |
| 2013-06-27 | VRNT@2004-01-02 | VRNT | 0.08362 | 3.1% | 0.2552% | 2.9% |  |
| 2013-06-20 | SJM@2004-01-02 | SJM | -0.10761 | -2.3% | 0.2522% | 2.9% |  |
| 2013-06-14 | VRNT@2004-01-02 | VRNT | 0.15050 | -1.5% | -0.2311% | -2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: -187% of the gross P&L (10% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 0.75% against 0.67%).
- Against the market: long side 0.82% a year (Sharpe 0.60), short side -0.16% (Sharpe -0.10; positive = its names lagged the market); long share 125%. Raw: long 7.06%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.02% | -0.03 | 0.26 |
| mid | 43% | 0.29% | 0.44 | 0.28 |
| high | 60% | 0.40% | 0.61 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOBE@2004-01-02 |  | 0.049% | 7.3% | 1085 |
| IHS@2005-11-11 | INFO | -0.048% | -7.2% | 1960 |
| TIBX@2004-01-02 |  | -0.043% | -6.4% | 313 |
| SONC@2004-01-02 |  | -0.040% | -6.0% | 1215 |
| FDS@2004-01-02 | FDS | 0.039% | 5.8% | 2053 |
| ADSK@2004-01-02 | ADSK | 0.039% | 5.8% | 2102 |
| RHAT@2004-01-02 |  | 0.034% | 5.1% | 1455 |
| ESL@2004-01-02 |  | -0.034% | -5.1% | 1233 |
| SNX@2004-01-02 | SNX | 0.030% | 4.5% | 1989 |
| AYI@2004-01-02 | AYI | 0.029% | 4.3% | 2086 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.07740 | 5.7% | 0.4407% | 6.6% |  |
| 2013-06-21 | IHS@2005-11-11 | IHS | -0.09733 | -3.2% | 0.3098% | 4.6% |  |
| 2013-06-14 | ADSK@2004-01-02 | ADSK | -0.12467 | -2.2% | 0.2745% | 4.1% |  |
| 2013-06-20 | FO@2004-01-02 | BEAM | 0.07830 | -3.3% | -0.2587% | -3.9% |  |
| 2013-06-25 | IHS@2005-11-11 | IHS | -0.09015 | 2.9% | -0.2582% | -3.9% |  |
| 2013-07-11 | CIEN@2004-01-02 | CIEN | 0.02340 | 10.2% | 0.2384% | 3.6% |  |
| 2013-06-20 | MW@2004-01-02 | MW | 0.10623 | -2.2% | -0.2352% | -3.5% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | 0.07420 | -3.2% | -0.2342% | -3.5% |  |
| 2013-06-20 | ADSK@2004-01-02 | ADSK | -0.08215 | -2.7% | 0.2187% | 3.3% |  |
| 2013-06-18 | MW@2004-01-02 | MW | 0.11921 | 1.8% | 0.2170% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.36 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **31,152**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
