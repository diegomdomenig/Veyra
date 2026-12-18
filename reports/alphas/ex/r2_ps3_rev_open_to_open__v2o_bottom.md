# r2_ps3_rev_open_to_open__v2o_bottom

__v2o within the less liquid half: mostly names whose VWAP falls back to the daily bar.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.03** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.71 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.07 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 14% / 4% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.55 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.45 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -2.31 |
| annual return, net of 5 bps | -1.41% |
| daily turnover | 13.8% |
| cost-model cost a year | 7.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / 0.22% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.03 | 0.75 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.89 | 0.45 |
| residual Sharpe after momentum and reversal | 0.71 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.79 |
| rank IC x 100 | 0.12 | 0.12 |
| IC t-stat | 1.55 | 1.30 |
| P&L t-stat, gross, unsmoothed | 2.34 | 1.43 |
| Sharpe, gross, best-net half-life | 0.19 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.45 |
| best-net half-life | 60 | 40 |
| style R² | 0.59 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.03 | **0.71** | -0.05 | 0.55 | 0.52 |
| unsmoothed (h0) | 0.89 | 0.61 | 0.00 | 0.28 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.24 | -0.07 | -0.02 | -0.00 | 0.10 | -0.64 | -0.28 | -0.29 | -0.26 | 0.28 | 0.35 | 0.25 | 0.25 | -0.21 | 0.59 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.94 | 0.89 | -14.85% | 16.82% | 133.5% |
| 2 | -2.45 | 1.03 | -7.00% | 9.69% | 76.9% |
| 5 | -1.51 | 0.85 | -4.20% | 6.32% | 50.2% |
| 10 | -0.97 | 0.72 | -2.66% | 4.40% | 34.9% |
| 20 | -0.65 | 0.53 | -1.81% | 3.02% | 24.0% |
| 40 | -0.49 | 0.31 | -1.44% | 2.10% | 16.7% |
| 60 | -0.47 | 0.19 | -1.41% | 1.73% | 13.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | -0.03 | 0.02 | -0.05 | -0.22 | -0.02 | -0.18 | -0.04 | -0.13 | -0.08 | -0.02 | 0.03 | 0.14 | 0.05 | -0.06 | 0.01 | -0.02 | 0.04 | -0.06 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 0.65 | -4.88 | -0.32 | -10.34 | 1.64 | 0.64 |
| 2013 | -0.29 | -1.02 | -7.32 | -1.16 | -12.94 | -0.25 | -1.32 |
| 2014 | -0.11 | -0.15 | -5.05 | -1.06 | -10.67 | -0.13 | -1.09 |
| 2015 | 0.47 | 1.04 | -3.11 | 0.76 | -7.25 | -1.13 | -1.66 |
| 2016 | 0.22 | 0.66 | -4.00 | 1.39 | -6.39 | 1.84 | 1.00 |
| 2017 | 0.50 | 0.88 | -3.95 | 2.12 | -7.07 | 0.60 | -0.25 |
| 2018 | 0.32 | 1.84 | -2.93 | 2.35 | -6.21 | 0.01 | -0.87 |
| 2019 | -0.38 | -0.19 | -5.09 | -1.15 | -10.31 | 1.28 | 0.48 |
| 2020 | 0.65 | 3.18 | 1.56 | 2.59 | -0.75 | 0.25 | -0.12 |
| 2021 | -0.14 | 0.30 | -3.19 | 0.66 | -5.86 | -1.11 | -1.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.03

- Top 1% of name-days: 65% of the gross P&L (14% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.90% against 2.93%).
- Against the market: long side 1.69% a year (Sharpe 0.71), short side 1.25% (Sharpe 0.59; positive = its names lagged the market); long share 58%. Raw: long 9.57%, short -6.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.71% | 0.85 | 0.66 |
| mid | 41% | 1.22% | 0.84 | 0.33 |
| high | 0% | 0.01% | 0.45 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.071% | 2.4% | 2517 |
| RETA@2016-05-26 | RETA | -0.069% | -2.3% | 837 |
| AIMT@2015-08-06 |  | 0.067% | 2.3% | 944 |
| INSM@2004-01-02 | INSM | 0.060% | 2.0% | 2054 |
| COKE@2004-01-02 | COKE | -0.056% | -1.9% | 2517 |
| WATT@2014-03-28 | WATT | 0.050% | 1.7% | 668 |
| CVM@2004-01-02 | CVM | 0.048% | 1.6% | 587 |
| OMER@2009-10-08 | OMER | -0.047% | -1.6% | 1741 |
| SPPI@2004-01-02 | SPPI | 0.047% | 1.6% | 1591 |
| USCR@2011-02-01 |  | -0.043% | -1.5% | 1489 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00411 | 171.6% | 0.7053% | 2.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00228 | 172.2% | 0.3935% | 1.3% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00348 | 84.4% | 0.2938% | 1.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00239 | 119.6% | 0.2854% | 1.0% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00357 | -73.9% | 0.2639% | 0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00233 | 110.5% | 0.2575% | 0.9% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00451 | 57.0% | -0.2570% | -0.9% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00337 | 66.0% | 0.2227% | 0.8% |  |
| 2012-07-16 | ALNY@2004-05-28 | ALNY | -0.00386 | 53.0% | -0.2049% | -0.7% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.00382 | 52.1% | -0.1989% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.89

- Top 1% of name-days: 58% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 2.15% against 2.21%).
- Against the market: long side 1.14% a year (Sharpe 0.52), short side 1.07% (Sharpe 0.52; positive = its names lagged the market); long share 52%. Raw: long 9.02%, short -6.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.93% | 0.53 | 0.67 |
| mid | 58% | 1.28% | 0.93 | 0.33 |
| high | -0% | -0.00% | -0.30 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.065% | 2.9% | 595 |
| CVM@2004-01-02 | CVM | 0.062% | 2.8% | 587 |
| AERI@2013-10-25 | AERI | -0.059% | -2.7% | 1544 |
| GIII@2004-01-02 | GIII | 0.059% | 2.7% | 2375 |
| ICPT@2012-10-11 | ICPT | -0.054% | -2.5% | 297 |
| DLPH@2017-12-05 | DLPH | -0.050% | -2.3% | 294 |
| CHRS@2014-11-06 | CHRS | 0.049% | 2.2% | 1490 |
| CWEI@2004-01-02 | CWEI | -0.048% | -2.2% | 1187 |
| PVAC@2016-12-28 | PVAC | 0.045% | 2.0% | 439 |
| RETA@2016-05-26 | RETA | -0.042% | -1.9% | 403 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00178 | 281.1% | -0.5004% | -2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00215 | 168.1% | 0.3606% | 1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00229 | 130.4% | -0.2993% | -1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00172 | 171.6% | 0.2953% | 1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00139 | 193.5% | 0.2698% | 1.2% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | -0.00432 | 59.8% | -0.2584% | -1.2% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00225 | 106.0% | -0.2385% | -1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00158 | 146.0% | 0.2304% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00133 | 170.8% | -0.2268% | -1.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00213 | 96.0% | 0.2040% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.21 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **7,632**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
