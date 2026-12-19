# r2_an32_pt_rev_own_prev

Target revision momentum on each broker's own previous target (Benzinga analyst items, G6 base chain: headline old target, else the same broker's previous valid target within 400 days): mean of dT = ln(T / T0) over the company's items known in the last 42 sessions, latest per broker; no position without one; gated z.

Family AN, catalogue idea AN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.50 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.60 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -34% / 25% / 26% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 3.11 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | 0.0070 / 3.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 2.02% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.11% / 0.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.44 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.51 | 0.38 |
| residual Sharpe after momentum and reversal | 0.50 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.49 |
| rank IC x 100 | 0.25 | 0.28 |
| IC t-stat | 3.11 | 2.79 |
| P&L t-stat, gross, unsmoothed | 1.76 | 1.33 |
| Sharpe, gross, best-net half-life | 0.56 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.50** | 0.91 | -0.04 | 0.73 |
| unsmoothed (h0) | 0.51 | 0.49 | 0.74 | -0.19 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.16 | 0.14 | 0.05 | -0.06 | -0.03 | 0.82 | 0.01 | 0.35 | 0.17 | -0.34 | -0.34 | -0.26 | -0.24 | 0.25 | 0.73 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.18 | 0.51 | 1.01% | 1.61% | 12.8% |
| 2 | 0.13 | 0.38 | 0.69% | 1.12% | 8.9% |
| 5 | 0.13 | 0.34 | 0.69% | 0.91% | 7.2% |
| 10 | 0.17 | 0.35 | 0.89% | 0.75% | 5.9% |
| 20 | 0.29 | 0.45 | 1.46% | 0.60% | 4.7% |
| 40 | 0.39 | 0.54 | 1.91% | 0.49% | 3.9% |
| 60 | 0.42 | 0.56 | 2.02% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.22 | 0.25 | 0.22 | 0.22 | 0.22 | 0.23 | 0.22 | 0.23 | 0.22 | 0.24 | 0.24 | 0.26 | 0.27 | 0.28 | 0.27 | 0.27 | 0.28 | 0.27 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.74 | 0.56 | 0.41 | -0.08 | 0.74 | 0.56 |
| 2013 | 0.47 | 1.64 | 1.44 | 1.61 | 1.11 | 1.64 | 1.44 |
| 2014 | 0.21 | 1.03 | 0.82 | 1.33 | 0.90 | 1.03 | 0.82 |
| 2015 | 0.35 | 1.19 | 1.06 | 1.33 | 1.00 | 1.19 | 1.06 |
| 2016 | -0.07 | -1.38 | -1.55 | -0.63 | -0.99 | -1.38 | -1.55 |
| 2017 | -0.09 | 1.31 | 1.15 | 0.39 | 0.13 | 1.31 | 1.15 |
| 2018 | 0.31 | 0.86 | 0.72 | 0.83 | 0.46 | 0.86 | 0.72 |
| 2019 | 0.05 | -0.97 | -1.10 | -0.09 | -0.45 | -0.97 | -1.10 |
| 2020 | 0.50 | 0.61 | 0.50 | 0.25 | -0.01 | 0.61 | 0.50 |
| 2021 | 0.54 | 1.40 | 1.25 | 0.68 | 0.26 | 1.40 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: -34% of the gross P&L (25% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 2.84% against 2.71%).
- Against the market: long side 2.11% a year (Sharpe 0.60), short side 0.63% (Sharpe 0.20; positive = its names lagged the market); long share 77%. Raw: long 9.96%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.21% | -0.13 | 0.19 |
| mid | 66% | 1.78% | 0.78 | 0.33 |
| high | 42% | 1.14% | 0.41 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZYNE@2015-08-05 | ZYNE | -0.206% | -7.6% | 425 |
| AMD@2004-01-02 | AMD | 0.171% | 6.3% | 1532 |
| INHX@2004-06-04 |  | 0.166% | 6.1% | 40 |
| FOSL@2004-01-02 | FOSL | -0.149% | -5.5% | 2053 |
| TDSC@2004-01-02 | DDD | 0.145% | 5.4% | 2434 |
| SQ@2015-11-19 | SQ | 0.125% | 4.6% | 1279 |
| VSI@2009-10-28 | VSI | 0.121% | 4.5% | 1469 |
| NVDA@2004-01-02 | NVDA | 0.112% | 4.1% | 2517 |
| AXON@2015-06-11 | AXON | 0.110% | 4.0% | 88 |
| AAVL@2014-07-31 | ADVM | 0.100% | 3.7% | 620 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.01120 | 140.1% | 1.5693% | 5.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.01395 | 87.7% | -1.2241% | -4.5% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.02290 | -35.5% | 0.8132% | 3.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00555 | 145.0% | 0.8044% | 3.0% |  |
| 2015-08-14 | AAVL@2014-07-31 | AAVL | -0.02781 | -27.6% | 0.7683% | 2.8% |  |
| 2015-11-04 | FBST@2004-01-02 | EFOI | 0.01980 | 37.0% | 0.7324% | 2.7% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.01348 | 52.5% | -0.7078% | -2.6% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.01328 | 50.0% | -0.6647% | -2.5% |  |
| 2018-01-08 | AXON@2015-06-11 | AXON | -0.01157 | -57.0% | 0.6592% | 2.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00534 | 120.1% | -0.6414% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: 0% of the gross P&L (23% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 2.67% against 2.87%).
- Against the market: long side 2.24% a year (Sharpe 0.58), short side 0.65% (Sharpe 0.15; positive = its names lagged the market); long share 77%. Raw: long 10.11%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.38% | -0.16 | 0.15 |
| mid | 31% | 0.90% | 0.31 | 0.31 |
| high | 82% | 2.34% | 0.62 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.457% | 15.9% | 252 |
| ALNY@2004-05-28 | ALNY | 0.398% | 13.8% | 1286 |
| ZYNE@2015-08-05 | ZYNE | -0.389% | -13.6% | 126 |
| ATW@2004-01-02 | ATW | -0.332% | -11.6% | 471 |
| SM@2004-01-02 | SM | 0.291% | 10.1% | 907 |
| AMD@2004-01-02 | AMD | 0.230% | 8.0% | 1078 |
| FOSL@2004-01-02 | FOSL | -0.200% | -7.0% | 446 |
| TROX@2012-06-18 | TROX | 0.193% | 6.7% | 135 |
| SHOP@2015-05-21 | SHOP | 0.192% | 6.7% | 916 |
| NCMI@2007-02-08 | NCMI | 0.186% | 6.5% | 404 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.10053 | -35.5% | 3.5691% | 12.4% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.06047 | 51.7% | 3.1266% | 10.9% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.04393 | 52.5% | -2.3067% | -8.0% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | -0.10382 | 21.2% | -2.2023% | -7.7% |  |
| 2017-10-02 | ZGNX@2010-11-23 | ZGNX | 0.16719 | 11.0% | 1.8364% | 6.4% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.05308 | -34.1% | -1.8088% | -6.3% |  |
| 2017-09-01 | ESPR@2013-06-26 | ESPR | 0.25952 | 6.8% | 1.7592% | 6.1% |  |
| 2017-08-24 | ZYNE@2015-08-05 | ZYNE | -0.21377 | 7.5% | -1.6042% | -5.6% |  |
| 2017-09-27 | AXON@2015-06-11 | AXON | -0.14820 | 10.4% | -1.5452% | -5.4% |  |
| 2017-10-03 | ZYNE@2015-08-05 | ZYNE | -0.12052 | 12.5% | -1.5117% | -5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.27 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **90,806**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
