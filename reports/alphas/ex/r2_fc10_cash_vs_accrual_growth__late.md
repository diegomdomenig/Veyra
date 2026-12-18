# r2_fc10_cash_vs_accrual_growth__late

Event study: the main score only 20-59 sessions after the 10-Q (names outside at 0): is there information past the short hold?.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.51** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.46 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.55 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 13% / 22% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 1.90 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / 0.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.35 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.08 | -0.16 |
| residual Sharpe after momentum and reversal | 0.46 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.39 |
| rank IC x 100 | 0.09 | 0.09 |
| IC t-stat | 1.90 | 1.95 |
| P&L t-stat, gross, unsmoothed | -0.27 | -0.54 |
| Sharpe, gross, best-net half-life | 0.50 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.51 | **0.46** | 0.05 | -0.01 | 0.04 |
| unsmoothed (h0) | -0.08 | -0.18 | 0.10 | 0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | -0.02 | -0.02 | -0.01 | -0.11 | 0.22 | 0.01 | 0.02 | 0.03 | -0.02 | -0.05 | -0.02 | -0.04 | 0.09 | 0.08 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.18 | -0.08 | -2.62% | 2.19% | 17.4% |
| 2 | -0.74 | 0.14 | -1.36% | 1.37% | 10.9% |
| 5 | -0.54 | 0.29 | -0.75% | 0.91% | 7.2% |
| 10 | -0.37 | 0.36 | -0.45% | 0.63% | 5.0% |
| 20 | -0.21 | 0.43 | -0.25% | 0.50% | 3.9% |
| 40 | -0.06 | 0.51 | -0.07% | 0.42% | 3.4% |
| 60 | -0.02 | 0.50 | -0.03% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.10 | 0.08 | 0.11 | 0.09 | 0.09 | 0.08 | 0.08 | 0.08 | 0.08 | 0.10 | 0.10 | 0.10 | 0.11 | 0.10 | 0.10 | 0.12 | 0.11 | 0.10 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | 1.83 | 1.35 | 0.54 | -0.50 | 1.93 | 1.48 |
| 2013 | 0.00 | 0.71 | -0.03 | 0.05 | -1.55 | 0.79 | 0.12 |
| 2014 | 0.17 | 0.28 | -0.43 | 1.16 | -0.36 | 0.35 | -0.30 |
| 2015 | 0.24 | 0.38 | -0.32 | 0.27 | -1.10 | 0.56 | -0.07 |
| 2016 | 0.14 | 0.93 | 0.27 | 1.03 | -0.08 | 1.02 | 0.41 |
| 2017 | 0.05 | 1.45 | 0.90 | -0.71 | -1.97 | 1.33 | 0.83 |
| 2018 | 0.22 | 1.72 | 1.09 | 0.57 | -0.72 | 1.59 | 1.01 |
| 2019 | -0.11 | -0.72 | -1.34 | -0.69 | -2.09 | -1.04 | -1.61 |
| 2020 | -0.24 | -2.81 | -3.26 | -2.07 | -2.75 | -2.65 | -3.07 |
| 2021 | 0.41 | 2.78 | 2.26 | 0.47 | -0.46 | 2.50 | 2.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.51

- Top 1% of name-days: 11% of the gross P&L (13% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 0.63% against 0.60%).
- Against the market: long side 0.46% a year (Sharpe 0.48), short side 0.13% (Sharpe 0.14; positive = its names lagged the market); long share 78%. Raw: long 8.33%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | -0.07% | -0.10 | 0.29 |
| mid | 65% | 0.39% | 0.54 | 0.31 |
| high | 46% | 0.28% | 0.37 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.077% | -12.8% | 2285 |
| FSLR@2006-11-17 | FSLR | 0.055% | 9.1% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.050% | 8.4% | 933 |
| ANR@2005-02-15 | ANR | 0.039% | 6.4% | 564 |
| MUR@2004-01-02 | MUR | 0.037% | 6.2% | 2517 |
| FLGT@2016-09-29 | FLGT | -0.036% | -6.0% | 434 |
| PTEN@2004-01-02 | PTEN | -0.036% | -5.9% | 2095 |
| TNDM@2013-11-14 | TNDM | 0.035% | 5.9% | 903 |
| AAPL@2004-01-02 | AAPL | 0.034% | 5.7% | 2517 |
| FOSL@2004-01-02 | FOSL | 0.034% | 5.6% | 1879 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00097 | 171.6% | -0.1667% | -2.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00157 | 103.9% | -0.1636% | -2.7% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00311 | 51.7% | 0.1605% | 2.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00177 | 85.3% | -0.1514% | -2.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00119 | 119.6% | -0.1420% | -2.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00110 | 121.7% | 0.1334% | 2.2% |  |
| 2012-07-24 | DV@2004-01-02 | DV | -0.00521 | -24.5% | 0.1279% | 2.1% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00147 | 81.1% | -0.1195% | -2.0% |  |
| 2012-07-27 | ANR@2005-02-15 | ANR | -0.00591 | 20.1% | -0.1189% | -2.0% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00163 | 72.0% | -0.1177% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: 321% of the gross P&L (20% of the absolute contributions); top 10 names: 320%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.03% against -0.18%).
- Against the market: long side 1.45% a year (Sharpe 0.67), short side -1.62% (Sharpe -0.77; positive = its names lagged the market); long share -822%. Raw: long 9.30%, short -9.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 149% | -0.27% | -0.23 | 0.28 |
| mid | -192% | 0.35% | 0.26 | 0.31 |
| high | 143% | -0.26% | -0.16 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.313% | 173.0% | 1359 |
| CONN@2004-01-02 | CONN | 0.157% | -86.9% | 946 |
| JWN@2004-01-02 | JWN | -0.120% | 66.3% | 1540 |
| PVH@2004-01-02 | PVH | -0.108% | 59.6% | 1439 |
| BWS@2004-01-02 | CAL | -0.104% | 57.3% | 1204 |
| RAD@2004-01-02 | RAD | -0.100% | 55.3% | 920 |
| ANF@2004-01-02 | ANF | 0.096% | -53.1% | 1379 |
| ARO@2004-01-02 | ARO | 0.093% | -51.3% | 334 |
| DKS@2004-01-02 | DKS | -0.092% | 50.9% | 1342 |
| MW@2004-01-02 | TLRD | -0.089% | 48.9% | 1150 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.01156 | 103.9% | -1.2017% | 66.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00564 | 114.4% | 0.6452% | -35.7% |  |
| 2014-02-20 | CONN@2004-01-02 | CONN | -0.01295 | -42.8% | 0.5548% | -30.7% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.01045 | 47.2% | -0.4929% | 27.3% |  |
| 2021-03-08 | GME@2004-01-02 | GME | -0.01128 | 41.2% | -0.4647% | 25.7% |  |
| 2020-11-09 | JWN@2004-01-02 | JWN | -0.01664 | 25.9% | -0.4302% | 23.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00250 | 171.6% | -0.4284% | 23.7% |  |
| 2015-11-06 | MW@2004-01-02 | MW | 0.00984 | -43.4% | -0.4271% | 23.6% |  |
| 2012-05-18 | ADSK@2004-01-02 | ADSK | -0.03302 | -12.9% | 0.4249% | -23.5% |  |
| 2012-05-23 | DELL@2004-01-02 | DELL | 0.02436 | -17.2% | -0.4184% | 23.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.12 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **47,966**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
