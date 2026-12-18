# r2_ps62_weekly_lag_cont__net4_top

__net4 within the more liquid half.

Family PS, catalogue idea PS62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.90 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.93 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 16% / 22% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 2.18 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.01 |
| Sharpe, net, traded one session later | -1.65 |
| Sharpe, net of the cost model ($100M) | -3.16 |
| annual return, net of 5 bps | -3.39% |
| daily turnover | 34.7% |
| cost-model cost a year | 8.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.66% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.67 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.57 | 0.25 |
| residual Sharpe after momentum and reversal | 0.90 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.75 |
| rank IC x 100 | 0.16 | 0.08 |
| IC t-stat | 2.18 | 0.77 |
| P&L t-stat, gross, unsmoothed | 1.95 | 0.89 |
| Sharpe, gross, best-net half-life | 0.55 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.50 | -1.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.81 | **0.90** | -0.12 | 0.03 | 0.07 |
| unsmoothed (h0) | 0.57 | 0.60 | 0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.12 | -0.06 | -0.03 | 0.05 | -0.02 | -0.33 | -0.03 | -0.07 | -0.13 | 0.14 | 0.13 | 0.11 | 0.06 | -0.09 | 0.14 | -1.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.20 | 0.57 | -18.13% | 19.13% | 151.9% |
| 2 | -6.89 | 0.64 | -15.57% | 16.76% | 133.0% |
| 5 | -5.77 | 0.73 | -12.47% | 13.78% | 109.4% |
| 10 | -4.41 | 0.80 | -9.13% | 10.54% | 83.6% |
| 20 | -3.01 | 0.81 | -6.14% | 7.54% | 59.8% |
| 40 | -1.93 | 0.68 | -4.12% | 5.32% | 42.2% |
| 60 | -1.50 | 0.55 | -3.39% | 4.38% | 34.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.03 | -0.03 | 0.03 | -0.06 | 0.04 | 0.06 | 0.07 | -0.00 | -0.09 | -0.03 | 0.05 | 0.07 | 0.07 | -0.07 | -0.12 | -0.02 | 0.06 | 0.13 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.69 | 0.68 | -2.24 | 2.29 | -9.80 | 0.30 | -0.88 |
| 2013 | 0.06 | 1.16 | -5.17 | 0.37 | -15.09 | 1.10 | -2.50 |
| 2014 | -0.12 | 0.62 | -3.64 | 0.38 | -10.20 | 0.67 | -1.68 |
| 2015 | 0.10 | 0.77 | -3.79 | 0.81 | -8.01 | 0.25 | -2.53 |
| 2016 | 0.36 | 1.24 | -3.00 | 1.63 | -7.53 | 1.01 | -1.55 |
| 2017 | -0.20 | -0.69 | -5.63 | -1.11 | -13.20 | -0.41 | -3.10 |
| 2018 | -0.09 | 1.36 | -3.27 | -0.18 | -11.19 | 1.11 | -1.35 |
| 2019 | 0.05 | 0.18 | -4.31 | 0.18 | -10.28 | -0.29 | -2.78 |
| 2020 | 0.48 | 1.94 | -0.76 | 0.71 | -4.46 | 1.58 | -0.21 |
| 2021 | 0.27 | 0.44 | -2.81 | 0.53 | -6.00 | 0.38 | -1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.81

- Top 1% of name-days: 46% of the gross P&L (16% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.73% against 1.65%).
- Against the market: long side 0.77% a year (Sharpe 0.42), short side 0.87% (Sharpe 0.40; positive = its names lagged the market); long share 47%. Raw: long 8.64%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.03% | 0.54 | 0.00 |
| mid | 25% | 0.41% | 0.31 | 0.36 |
| high | 73% | 1.21% | 0.84 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.127% | -7.7% | 2327 |
| INHX@2004-06-04 |  | 0.120% | 7.3% | 39 |
| GME@2004-01-02 | GME | -0.104% | -6.3% | 2283 |
| MARA@2014-07-28 | MARA | 0.100% | 6.0% | 250 |
| PBYI@2012-10-19 | PBYI | 0.088% | 5.3% | 1950 |
| SM@2004-01-02 | SM | 0.062% | 3.8% | 2297 |
| AMC@2013-12-18 | AMC | 0.060% | 3.6% | 1007 |
| ENPH@2012-03-30 | ENPH | 0.058% | 3.5% | 653 |
| CLVS@2011-11-16 | CLVS | 0.058% | 3.5% | 1909 |
| APA@2004-01-02 | APA | 0.057% | 3.4% | 2496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00942 | 199.7% | -1.8805% | -11.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00835 | 140.1% | 1.1699% | 7.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00347 | 295.4% | 1.0254% | 6.2% |  |
| 2021-01-06 | MARA@2014-07-28 | MARA | 0.02103 | 24.8% | 0.5216% | 3.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00352 | 134.8% | -0.4743% | -2.9% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | -0.01135 | -35.6% | 0.4044% | 2.5% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | 0.01111 | 31.8% | 0.3538% | 2.1% |  |
| 2020-03-05 | NVAX@2004-01-02 | NVAX | 0.02224 | 13.7% | 0.3046% | 1.8% |  |
| 2017-08-03 | CZN@2004-01-02 | FTR | 0.01886 | -14.7% | -0.2776% | -1.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00283 | -92.8% | -0.2628% | -1.6% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.57

- Top 1% of name-days: 32% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.33% against 1.25%).
- Against the market: long side 0.44% a year (Sharpe 0.22), short side 0.84% (Sharpe 0.41; positive = its names lagged the market); long share 34%. Raw: long 8.28%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 53% | 0.66% | 0.58 | 0.34 |
| high | 47% | 0.59% | 0.36 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.050% | 4.0% | 1276 |
| HZNP@2011-07-28 | HZNP | 0.047% | 3.7% | 1593 |
| WLL@2004-01-02 | WLL | -0.044% | -3.5% | 1968 |
| NXPI@2010-08-06 | NXPI | 0.041% | 3.3% | 2517 |
| CODX@2017-07-12 | CODX | -0.041% | -3.3% | 175 |
| OXY@2004-01-02 | OXY | 0.040% | 3.2% | 2517 |
| COTY@2013-06-13 | COTY | -0.039% | -3.1% | 1500 |
| CRC@2014-12-01 | CRC | 0.037% | 3.0% | 611 |
| AEGR@2010-10-22 | AEGR | 0.037% | 2.9% | 431 |
| SM@2004-01-02 | SM | 0.036% | 2.9% | 2281 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00180 | 295.4% | 0.5320% | 4.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00257 | 134.8% | -0.3462% | -2.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00122 | 199.7% | -0.2446% | -2.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00263 | -92.8% | -0.2437% | -1.9% | yes |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00336 | -64.1% | -0.2154% | -1.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00214 | 97.6% | -0.2090% | -1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00182 | 103.9% | -0.1888% | -1.5% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00272 | 67.6% | -0.1842% | -1.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00203 | 87.0% | 0.1765% | 1.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00168 | 92.7% | -0.1553% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.26 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **72,620**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
