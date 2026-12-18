# r2_fc6_sue_streak__frac12_er

Mean of the centred ranks of the EPS and revenue 12-quarter track records (both state).

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.62 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.87 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -62% / 13% / -9% |
| rank IC (1 session ahead), mean | 0.0080 |
| IC information ratio, annualised | 2.60 |
| IC t-stat (Newey-West, 10 lags) | 7.71 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0080 / 7.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.41% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.54 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.73 | 0.46 |
| residual Sharpe after momentum and reversal | 0.62 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.65 |
| rank IC x 100 | 0.80 | 0.96 |
| IC t-stat | 7.71 | 7.54 |
| P&L t-stat, gross, unsmoothed | 2.22 | 1.45 |
| Sharpe, gross, best-net half-life | 0.76 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.76 | **0.62** | 0.17 | 0.02 | 0.22 |
| unsmoothed (h0) | 0.73 | 0.54 | 0.21 | 0.05 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | 0.08 | 0.10 | -0.04 | 0.03 | 0.42 | -0.05 | 0.55 | 0.03 | -0.37 | -0.38 | -0.10 | -0.30 | 0.40 | 0.52 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.40 | 0.73 | 0.73% | 0.33% | 2.6% |
| 2 | 0.41 | 0.71 | 0.73% | 0.28% | 2.3% |
| 5 | 0.41 | 0.71 | 0.72% | 0.27% | 2.2% |
| 10 | 0.41 | 0.71 | 0.72% | 0.26% | 2.1% |
| 20 | 0.43 | 0.73 | 0.73% | 0.26% | 2.0% |
| 40 | 0.45 | 0.75 | 0.75% | 0.25% | 2.0% |
| 60 | 0.46 | 0.76 | 0.77% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.80 | 0.79 | 0.78 | 0.77 | 0.77 | 0.77 | 0.77 | 0.76 | 0.76 | 0.76 | 0.75 | 0.75 | 0.74 | 0.73 | 0.72 | 0.72 | 0.73 | 0.72 | 0.72 | 0.71 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.91 | 1.10 | 0.70 | 1.14 | 0.69 | 1.10 | 0.70 |
| 2013 | 0.44 | 0.27 | -0.21 | -0.07 | -0.60 | 0.27 | -0.21 |
| 2014 | 0.41 | 0.42 | 0.00 | 0.69 | 0.20 | 0.42 | 0.00 |
| 2015 | 1.37 | 2.71 | 2.35 | 2.69 | 2.33 | 2.71 | 2.35 |
| 2016 | 0.09 | -1.30 | -1.61 | -1.23 | -1.54 | -1.30 | -1.61 |
| 2017 | 1.37 | 1.36 | 1.05 | 1.60 | 1.26 | 1.36 | 1.05 |
| 2018 | 1.06 | 2.14 | 1.87 | 2.14 | 1.82 | 2.14 | 1.87 |
| 2019 | 0.68 | 0.04 | -0.28 | -0.27 | -0.64 | 0.04 | -0.28 |
| 2020 | 0.71 | 1.23 | 0.97 | 0.91 | 0.66 | 1.23 | 0.97 |
| 2021 | 0.94 | -0.04 | -0.25 | 0.17 | -0.06 | -0.04 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.76

- Top 1% of name-days: -62% of the gross P&L (13% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.42% against 1.27%).
- Against the market: long side 0.87% a year (Sharpe 0.78), short side 0.41% (Sharpe 0.37; positive = its names lagged the market); long share 68%. Raw: long 8.73%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.54% | 0.65 | 0.30 |
| mid | 45% | 0.57% | 0.67 | 0.32 |
| high | 13% | 0.16% | 0.16 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.077% | -6.1% | 2285 |
| BAC@2004-01-02 | BAC | -0.067% | -5.3% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.065% | 5.1% | 2517 |
| SYNA@2004-01-02 | SYNA | -0.045% | -3.6% | 2309 |
| BOOT@2014-10-30 | BOOT | 0.045% | 3.5% | 1368 |
| APOL@2004-01-02 |  | 0.044% | 3.5% | 1294 |
| IMMU@2004-01-02 |  | -0.039% | -3.1% | 926 |
| MSTR@2004-01-02 | MSTR | -0.039% | -3.1% | 2181 |
| CSC@2004-01-02 |  | -0.039% | -3.0% | 1340 |
| POOL@2004-01-02 | POOL | 0.036% | 2.8% | 2379 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00135 | 134.8% | -0.1815% | -1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00055 | 295.4% | -0.1639% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00090 | 171.6% | -0.1536% | -1.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00151 | 101.1% | 0.1530% | 1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00103 | 145.0% | 0.1488% | 1.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00132 | 103.9% | -0.1376% | -1.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00141 | 92.4% | 0.1306% | 1.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00147 | 87.3% | 0.1287% | 1.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00186 | 68.6% | -0.1278% | -1.0% |  |
| 2012-05-16 | JCP@2004-01-02 | JCP | -0.00632 | -19.7% | 0.1246% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.73

- Top 1% of name-days: -72% of the gross P&L (12% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.47% against 1.31%).
- Against the market: long side 0.82% a year (Sharpe 0.70), short side 0.50% (Sharpe 0.43; positive = its names lagged the market); long share 62%. Raw: long 8.69%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.55% | 0.66 | 0.30 |
| mid | 46% | 0.61% | 0.69 | 0.32 |
| high | 11% | 0.15% | 0.14 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.083% | -6.3% | 2285 |
| NFLX@2004-01-02 | NFLX | 0.067% | 5.1% | 2517 |
| BAC@2004-01-02 | BAC | -0.064% | -4.9% | 2517 |
| APOL@2004-01-02 |  | 0.044% | 3.3% | 1294 |
| BOOT@2014-10-30 | BOOT | 0.040% | 3.0% | 1368 |
| MU@2004-01-02 | MU | -0.039% | -3.0% | 2329 |
| SYNA@2004-01-02 | SYNA | -0.039% | -3.0% | 2248 |
| CSC@2004-01-02 |  | -0.037% | -2.8% | 1340 |
| MSTR@2004-01-02 | MSTR | -0.037% | -2.8% | 2181 |
| POOL@2004-01-02 | POOL | 0.035% | 2.7% | 2379 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00142 | 134.8% | -0.1917% | -1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00062 | 295.4% | -0.1829% | -1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00167 | 103.9% | -0.1739% | -1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00127 | 130.0% | 0.1657% | 1.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00150 | 101.1% | 0.1514% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00085 | 171.6% | -0.1465% | -1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00100 | 145.0% | 0.1455% | 1.1% |  |
| 2012-05-16 | JCP@2004-01-02 | JCP | -0.00686 | -19.7% | 0.1352% | 1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00140 | 95.2% | -0.1334% | -1.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00140 | 92.7% | -0.1302% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.89 | 0.79 | 0.70 |

## Trials

Trials in this window, every evaluation counted: **47,028**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
