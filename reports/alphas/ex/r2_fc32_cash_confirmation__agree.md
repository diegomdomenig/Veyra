# r2_fc32_cash_confirmation__agree

Concordance: sign(e) x min(|e|, |c|) where the release surprise and the 10-Q's cash-flow surprise agree, 0 where they disagree; held 60 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.09 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.36 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -157% / 14% / -19% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.93 |
| IC t-stat (Newey-West, 10 lags) | 5.60 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 44% |
| event IC (scored names only), mean / t-stat | 0.0083 / 6.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.00% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / 0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.20 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.28 | 0.20 |
| residual Sharpe after momentum and reversal | 0.09 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.27 |
| rank IC x 100 | 0.39 | 0.44 |
| IC t-stat | 5.60 | 5.43 |
| P&L t-stat, gross, unsmoothed | 0.89 | 0.62 |
| Sharpe, gross, best-net half-life | 0.32 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.32 | **0.09** | 0.27 | -0.00 | 0.44 |
| unsmoothed (h0) | 0.28 | 0.04 | 0.26 | 0.00 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.18 | -0.00 | 0.01 | -0.01 | -0.09 | 0.60 | -0.03 | 0.19 | 0.17 | -0.21 | -0.25 | 0.01 | -0.13 | 0.32 | 0.49 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.28 | -0.79% | 1.05% | 8.3% |
| 2 | -0.48 | 0.06 | -0.86% | 0.72% | 5.7% |
| 5 | -0.42 | 0.03 | -0.77% | 0.56% | 4.5% |
| 10 | -0.32 | 0.08 | -0.58% | 0.47% | 3.7% |
| 20 | -0.16 | 0.20 | -0.30% | 0.41% | 3.2% |
| 40 | -0.04 | 0.29 | -0.07% | 0.36% | 2.8% |
| 60 | 0.00 | 0.32 | 0.00% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.33 | 0.30 | 0.29 | 0.29 | 0.27 | 0.26 | 0.27 | 0.26 | 0.25 | 0.25 | 0.24 | 0.25 | 0.24 | 0.24 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 2.40 | 2.06 | 1.44 | 0.60 | 2.40 | 2.06 |
| 2013 | -0.01 | -0.17 | -0.62 | -1.08 | -2.27 | -0.17 | -0.62 |
| 2014 | 0.52 | 0.73 | 0.25 | 0.80 | -0.31 | 0.73 | 0.25 |
| 2015 | 1.00 | 1.38 | 1.07 | 1.92 | 1.16 | 1.38 | 1.07 |
| 2016 | 0.41 | -0.85 | -1.16 | -0.16 | -0.99 | -0.85 | -1.16 |
| 2017 | 0.92 | -0.01 | -0.34 | 1.05 | 0.18 | -0.01 | -0.34 |
| 2018 | 0.19 | 0.63 | 0.25 | 0.14 | -0.79 | 0.63 | 0.25 |
| 2019 | -0.33 | -2.06 | -2.46 | -1.49 | -2.38 | -2.06 | -2.46 |
| 2020 | 0.03 | -0.87 | -1.08 | -1.17 | -1.55 | -0.87 | -1.08 |
| 2021 | 0.79 | 2.57 | 2.28 | 2.60 | 1.88 | 2.57 | 2.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.32

- Top 1% of name-days: -157% of the gross P&L (14% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.65% against 0.58%).
- Against the market: long side 0.43% a year (Sharpe 0.34), short side 0.16% (Sharpe 0.14; positive = its names lagged the market); long share 73%. Raw: long 8.30%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.09% | -0.10 | 0.29 |
| mid | 59% | 0.34% | 0.39 | 0.32 |
| high | 57% | 0.33% | 0.29 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.056% | -9.5% | 565 |
| AMZN@2004-01-02 | AMZN | -0.045% | -7.7% | 2517 |
| W@2014-10-02 | W | -0.043% | -7.4% | 1294 |
| GME@2004-01-02 | GME | -0.042% | -7.1% | 2285 |
| GPS@2004-01-02 | GPS | -0.041% | -6.9% | 2517 |
| AMD@2004-01-02 | AMD | 0.039% | 6.7% | 1385 |
| WTW@2004-01-02 | WW | 0.038% | 6.6% | 2257 |
| EDMC@2009-10-02 | EDMC | 0.038% | 6.5% | 109 |
| HPQ@2004-01-02 | HPQ | 0.037% | 6.3% | 2517 |
| PRTA@2012-12-21 | PRTA | -0.037% | -6.3% | 1676 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00207 | 171.6% | -0.3548% | -6.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00164 | 130.0% | 0.2134% | 3.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00137 | 151.2% | -0.2075% | -3.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00204 | 95.9% | 0.1954% | 3.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00136 | 119.6% | -0.1621% | -2.8% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00480 | -32.8% | 0.1572% | 2.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00133 | 112.2% | -0.1494% | -2.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00123 | 120.1% | 0.1476% | 2.5% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00163 | 87.3% | 0.1422% | 2.4% |  |
| 2012-04-27 | AMZN@2004-01-02 | AMZN | -0.00895 | 15.7% | -0.1409% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -290% of the gross P&L (13% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.60% against 0.51%).
- Against the market: long side 0.65% a year (Sharpe 0.52), short side -0.15% (Sharpe -0.12; positive = its names lagged the market); long share 129%. Raw: long 8.52%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.12% | 0.14 | 0.29 |
| mid | 11% | 0.05% | 0.06 | 0.32 |
| high | 65% | 0.33% | 0.31 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.045% | -8.9% | 505 |
| PTCT@2013-06-20 | PTCT | 0.045% | 8.9% | 1443 |
| CSC@2004-01-02 |  | -0.045% | -8.8% | 994 |
| HPQ@2004-01-02 | HPQ | 0.044% | 8.7% | 2334 |
| FSLR@2006-11-17 | FSLR | 0.040% | 7.8% | 2270 |
| WTW@2004-01-02 | WW | 0.039% | 7.7% | 2049 |
| DV@2004-01-02 | ATGE | 0.038% | 7.5% | 2262 |
| ANR@2005-02-15 | ANR | 0.038% | 7.4% | 503 |
| ESPR@2013-06-26 | ESPR | -0.035% | -6.9% | 1472 |
| TSRO@2012-06-28 |  | -0.035% | -6.8% | 1026 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.01454 | 18.5% | -0.2696% | -5.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00079 | 295.4% | -0.2340% | -4.6% |  |
| 2012-02-14 | BKS@2004-01-02 | BKS | 0.02494 | 9.3% | 0.2313% | 4.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00114 | 151.2% | -0.1726% | -3.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00097 | 171.6% | -0.1659% | -3.3% |  |
| 2012-04-18 | GNW@2004-05-25 | GNW | 0.00644 | -23.8% | -0.1531% | -3.0% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00162 | 92.5% | 0.1500% | 3.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00133 | 112.2% | -0.1496% | -2.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00115 | 130.0% | 0.1495% | 2.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00114 | 130.4% | 0.1486% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.33 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **78,654**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
