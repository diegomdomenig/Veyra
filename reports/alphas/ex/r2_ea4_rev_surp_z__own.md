# r2_ea4_rev_surp_z__own

EA4 main score only on releases with their own scale (at least 4 previous revenue surprises; no fallback).

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.32 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.58 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -107% / 13% / -3% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.70 |
| IC t-stat (Newey-West, 10 lags) | 4.54 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0051 / 4.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.22% / -0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.42 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.25 | 0.24 |
| residual Sharpe after momentum and reversal | 0.32 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.49 |
| rank IC x 100 | 0.40 | 0.44 |
| IC t-stat | 4.54 | 4.70 |
| P&L t-stat, gross, unsmoothed | 0.74 | 0.76 |
| Sharpe, gross, best-net half-life | 0.50 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.50 | **0.32** | 0.36 | 0.01 | 0.56 |
| unsmoothed (h0) | 0.25 | 0.07 | 0.25 | -0.02 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.18 | 0.06 | -0.06 | 0.07 | 0.68 | -0.02 | 0.43 | 0.11 | -0.39 | -0.35 | -0.29 | -0.26 | 0.42 | 0.61 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | 0.25 | -1.39% | 1.63% | 12.9% |
| 2 | -0.47 | 0.26 | -0.82% | 1.08% | 8.5% |
| 5 | -0.19 | 0.37 | -0.32% | 0.74% | 5.9% |
| 10 | 0.01 | 0.42 | 0.01% | 0.53% | 4.2% |
| 20 | 0.12 | 0.44 | 0.23% | 0.41% | 3.2% |
| 40 | 0.22 | 0.48 | 0.45% | 0.34% | 2.7% |
| 60 | 0.26 | 0.50 | 0.57% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.43 | 0.40 | 0.39 | 0.41 | 0.43 | 0.43 | 0.44 | 0.42 | 0.42 | 0.42 | 0.41 | 0.40 | 0.40 | 0.35 | 0.35 | 0.35 | 0.34 | 0.36 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.39 | 0.24 | -0.11 | 1.42 | 0.65 | 0.24 | -0.11 |
| 2014 | 0.18 | 1.77 | 1.30 | 1.15 | -0.71 | 1.77 | 1.30 |
| 2015 | 0.56 | 1.47 | 1.20 | 0.57 | -0.48 | 1.47 | 1.20 |
| 2016 | 0.10 | -2.48 | -2.76 | -2.07 | -3.38 | -2.48 | -2.76 |
| 2017 | 0.43 | 1.76 | 1.45 | 0.48 | -0.86 | 1.76 | 1.45 |
| 2018 | 0.46 | 1.45 | 1.15 | -0.21 | -1.53 | 1.45 | 1.15 |
| 2019 | 0.44 | -0.68 | -0.95 | 0.07 | -1.00 | -0.68 | -0.95 |
| 2020 | 0.53 | 0.83 | 0.66 | 1.13 | 0.41 | 0.83 | 0.66 |
| 2021 | 0.51 | 1.01 | 0.78 | -0.42 | -1.45 | 1.01 | 0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.50

- Top 1% of name-days: -107% of the gross P&L (13% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.25% against 1.09%).
- Against the market: long side 1.22% a year (Sharpe 1.00), short side -0.13% (Sharpe -0.11; positive = its names lagged the market); long share 112%. Raw: long 7.45%, short -6.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.04% | 0.05 | 0.27 |
| mid | 53% | 0.59% | 0.58 | 0.28 |
| high | 43% | 0.47% | 0.46 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.082% | -7.5% | 1873 |
| ADSK@2004-01-02 | ADSK | 0.057% | 5.2% | 2154 |
| STMP@2004-01-02 |  | 0.047% | 4.3% | 2078 |
| PKE@2004-01-02 | PKE | -0.043% | -3.9% | 67 |
| IHS@2005-11-11 | INFO | -0.043% | -3.9% | 2149 |
| WAG@2004-01-02 | WBA | -0.042% | -3.9% | 2146 |
| SNX@2004-01-02 | SNX | 0.041% | 3.7% | 2144 |
| ESL@2004-01-02 |  | -0.041% | -3.7% | 1459 |
| HUBS@2014-10-09 | HUBS | 0.039% | 3.6% | 1483 |
| FIVN@2014-04-04 | FIVN | 0.038% | 3.5% | 1299 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.11694 | 5.7% | 0.6657% | 6.1% |  |
| 2013-07-11 | CIEN@2004-01-02 | CIEN | 0.04330 | 10.2% | 0.4411% | 4.0% |  |
| 2013-06-14 | ADSK@2004-01-02 | ADSK | -0.17829 | -2.2% | 0.3926% | 3.6% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | 0.10784 | -3.2% | -0.3404% | -3.1% |  |
| 2013-06-20 | ADSK@2004-01-02 | ADSK | -0.11517 | -2.7% | 0.3065% | 2.8% |  |
| 2013-06-21 | VRNT@2004-01-02 | VRNT | 0.11236 | 2.7% | 0.3047% | 2.8% |  |
| 2013-06-25 | ZQK@2004-01-02 | ZQK | -0.05220 | 5.7% | -0.2975% | -2.7% |  |
| 2013-06-20 | MW@2004-01-02 | MW | 0.12965 | -2.2% | -0.2870% | -2.6% |  |
| 2013-06-14 | VRNT@2004-01-02 | VRNT | 0.17829 | -1.5% | -0.2737% | -2.5% |  |
| 2013-06-24 | DBRN@2004-01-02 | ASNA | -0.11940 | -2.1% | 0.2465% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: -157% of the gross P&L (14% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.66% against 0.46%).
- Against the market: long side 1.18% a year (Sharpe 0.84), short side -0.74% (Sharpe -0.48; positive = its names lagged the market); long share 268%. Raw: long 7.43%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.09% | 0.10 | 0.27 |
| mid | 28% | 0.13% | 0.12 | 0.28 |
| high | 52% | 0.24% | 0.24 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.173% | -38.0% | 1255 |
| BBBY@2004-01-02 | BBBY | -0.066% | -14.4% | 1313 |
| OXM@2004-01-02 | OXM | -0.060% | -13.1% | 1401 |
| CONN@2004-01-02 | CONN | 0.058% | 12.6% | 1119 |
| PKE@2004-01-02 | PKE | -0.057% | -12.6% | 43 |
| LE@2014-04-07 | LE | 0.056% | 12.3% | 1028 |
| DBRN@2004-01-02 | ASNA | 0.054% | 12.0% | 527 |
| IHS@2005-11-11 | INFO | -0.053% | -11.5% | 1386 |
| BOBE@2004-01-02 |  | 0.050% | 11.0% | 773 |
| TITN@2007-12-06 | TITN | 0.046% | 10.0% | 506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.09931 | 5.7% | 0.5654% | 12.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00325 | 134.8% | -0.4383% | -9.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00444 | 92.7% | -0.4117% | -9.1% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00613 | 57.4% | -0.3518% | -7.7% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | 0.00850 | 40.2% | 0.3417% | 7.5% |  |
| 2013-06-20 | MW@2004-01-02 | MW | 0.13894 | -2.2% | -0.3076% | -6.8% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00593 | 51.1% | -0.3029% | -6.7% |  |
| 2013-06-18 | MW@2004-01-02 | MW | 0.16444 | 1.8% | 0.2994% | 6.6% |  |
| 2013-07-11 | CIEN@2004-01-02 | CIEN | 0.02925 | 10.2% | 0.2980% | 6.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00170 | 172.2% | 0.2935% | 6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.43 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **30,172**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
