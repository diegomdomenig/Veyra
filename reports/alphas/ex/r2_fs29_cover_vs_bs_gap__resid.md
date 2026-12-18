# r2_fs29_cover_vs_bs_gap__resid

-X residualised each session on one-year net issuance (cover counts) among names in the 42-session hold: what X adds to known issuance.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.20** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.02 / -0.25 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.27 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 14% / 32% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.73 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.38 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / -0.55% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.28 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.11 | 0.02 |
| residual Sharpe after momentum and reversal | 0.02 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.33 |
| rank IC x 100 | 0.04 | 0.04 |
| IC t-stat | 0.73 | 0.68 |
| P&L t-stat, gross, unsmoothed | -0.38 | 0.08 |
| Sharpe, gross, best-net half-life | 0.11 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.14 |
| best-net half-life | 40 | 20 |
| style R² | 0.18 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.20 | **0.02** | 0.08 | 0.06 | 0.06 |
| unsmoothed (h0) | -0.11 | -0.25 | 0.08 | 0.07 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.03 | 0.14 | 0.07 | -0.03 | 0.08 | 0.16 | -0.10 | 0.27 | 0.01 | -0.20 | -0.16 | -0.25 | -0.18 | 0.27 | 0.18 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | -0.11 | -2.63% | 2.12% | 16.8% |
| 2 | -0.68 | 0.05 | -1.44% | 1.30% | 10.3% |
| 5 | -0.44 | 0.17 | -0.80% | 0.86% | 6.8% |
| 10 | -0.30 | 0.20 | -0.51% | 0.60% | 4.7% |
| 20 | -0.26 | 0.14 | -0.46% | 0.46% | 3.6% |
| 40 | -0.25 | 0.11 | -0.45% | 0.39% | 3.1% |
| 60 | -0.26 | 0.07 | -0.47% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.06 | 0.04 | 0.03 | 0.05 | 0.07 | 0.05 | 0.05 | 0.06 | 0.06 | 0.03 | 0.05 | 0.05 | 0.04 | 0.07 | 0.06 | 0.05 | 0.04 | 0.05 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -0.84 | -1.47 | 0.16 | -1.21 | -0.58 | -1.05 |
| 2013 | -0.09 | -0.04 | -0.71 | -0.00 | -1.24 | -1.19 | -1.67 |
| 2014 | -0.02 | 0.07 | -0.46 | -1.08 | -2.14 | -0.90 | -1.25 |
| 2015 | 0.12 | 0.76 | 0.25 | 1.23 | 0.19 | 0.90 | 0.52 |
| 2016 | -0.15 | -0.26 | -0.80 | -1.90 | -3.08 | 0.53 | 0.13 |
| 2017 | 0.17 | 0.73 | 0.18 | -0.39 | -1.69 | 0.45 | 0.05 |
| 2018 | 0.20 | 0.32 | -0.24 | -0.65 | -1.90 | 1.26 | 0.87 |
| 2019 | 0.00 | 0.64 | 0.01 | 1.62 | 0.32 | 0.40 | -0.06 |
| 2020 | 0.17 | 1.04 | 0.69 | 0.08 | -0.76 | 1.13 | 0.86 |
| 2021 | 0.06 | -0.67 | -1.03 | -0.18 | -0.80 | -1.19 | -1.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.20

- Top 1% of name-days: 26% of the gross P&L (14% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.45% against 0.34%).
- Against the market: long side 0.90% a year (Sharpe 0.51), short side -0.57% (Sharpe -0.37; positive = its names lagged the market); long share 271%. Raw: long 8.76%, short -8.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.02% | 0.03 | 0.35 |
| mid | 46% | 0.16% | 0.15 | 0.36 |
| high | 47% | 0.16% | 0.17 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.087% | -25.8% | 2285 |
| PBYI@2012-10-19 | PBYI | 0.086% | 25.6% | 1951 |
| ICPT@2012-10-11 | ICPT | -0.085% | -25.1% | 2014 |
| HPQ@2004-01-02 | HPQ | 0.069% | 20.6% | 2517 |
| AVII@2004-01-02 | SRPT | 0.067% | 20.0% | 2328 |
| SOLR@2008-07-24 |  | 0.062% | 18.5% | 474 |
| PAYC@2014-04-15 | PAYC | -0.057% | -17.0% | 1701 |
| ASPS@2009-08-10 | ASPS | -0.054% | -16.1% | 2143 |
| ALNY@2004-05-28 | ALNY | 0.053% | 15.9% | 2517 |
| MNK@2013-07-01 | MNK | 0.053% | 15.8% | 1302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00268 | 281.1% | -0.7531% | -22.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00250 | 134.8% | -0.3371% | -10.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00269 | 101.1% | -0.2721% | -8.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00251 | 108.0% | -0.2712% | -8.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00157 | 168.1% | 0.2641% | 7.9% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00359 | 72.5% | -0.2607% | -7.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00279 | -92.8% | 0.2589% | 7.7% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00189 | 130.0% | 0.2458% | 7.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00135 | 171.6% | 0.2312% | 6.9% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00260 | 88.3% | -0.2296% | -6.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: 60% of the gross P&L (16% of the absolute contributions); top 10 names: 164%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.14% against -0.26%).
- Against the market: long side 0.93% a year (Sharpe 0.43), short side -1.18% (Sharpe -0.50; positive = its names lagged the market); long share -379%. Raw: long 8.78%, short -9.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | -0.16% | -0.13 | 0.33 |
| mid | 44% | -0.11% | -0.09 | 0.35 |
| high | -7% | 0.02% | 0.01 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.285% | 109.6% | 1493 |
| CVM@2004-01-02 | CVM | -0.130% | 50.1% | 205 |
| BLI@2004-01-02 | BIG | -0.111% | 42.6% | 1680 |
| HPQ@2004-01-02 | HPQ | 0.091% | -35.0% | 886 |
| AVAV@2007-01-23 | AVAV | 0.090% | -34.4% | 1664 |
| BBY@2004-01-02 | BBY | 0.086% | -33.0% | 1623 |
| PMTC@2004-01-02 | PTC | -0.083% | 31.7% | 1682 |
| ICPT@2012-10-11 | ICPT | -0.081% | 30.9% | 557 |
| PAY@2005-04-29 | PAY | -0.078% | 30.0% | 1131 |
| LE@2014-04-07 | LE | 0.075% | -28.7% | 1055 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.01117 | 134.8% | -1.5055% | 57.9% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01852 | 72.5% | -1.3435% | 51.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00385 | 281.1% | -1.0817% | 41.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00942 | 92.7% | -0.8736% | 33.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01136 | 67.9% | -0.7714% | 29.6% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.01345 | -44.3% | 0.5958% | -22.9% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00952 | -60.0% | 0.5715% | -22.0% |  |
| 2021-01-29 | CVM@2004-01-02 | CVM | -0.01905 | 28.6% | -0.5449% | 20.9% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00875 | 57.4% | -0.5023% | 19.3% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.01092 | 45.4% | -0.4956% | 19.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.02 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **10,404**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
