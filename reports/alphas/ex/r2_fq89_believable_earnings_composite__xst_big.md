# r2_fq89_believable_earnings_composite__xst_big

__xst in the 1,000 largest names by previous-close market cap only.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.89 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.80 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -29% / 12% / 22% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 2.08 |
| IC t-stat (Newey-West, 10 lags) | 5.97 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0065 / 6.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.46 |
| annual return, net of 5 bps | 0.82% |
| daily turnover | 1.8% |
| cost-model cost a year | 0.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 0.75% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.33 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.78 | 0.33 |
| residual Sharpe after momentum and reversal | 0.89 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.37 |
| rank IC x 100 | 0.38 | 0.41 |
| IC t-stat | 5.97 | 4.77 |
| P&L t-stat, gross, unsmoothed | 2.20 | 0.93 |
| Sharpe, gross, best-net half-life | 0.80 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.80 | **0.89** | 0.09 | -0.08 | 0.10 |
| unsmoothed (h0) | 0.78 | 0.83 | 0.11 | -0.06 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.14 | -0.02 | 0.08 | -0.00 | -0.16 | 0.21 | 0.20 | 0.27 | 0.05 | -0.17 | -0.33 | -0.04 | -0.36 | 0.14 | 0.28 | 0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.33 | 0.78 | 0.56% | 0.50% | 4.0% |
| 2 | 0.40 | 0.74 | 0.66% | 0.32% | 2.6% |
| 5 | 0.40 | 0.71 | 0.66% | 0.28% | 2.2% |
| 10 | 0.40 | 0.71 | 0.66% | 0.25% | 2.0% |
| 20 | 0.43 | 0.72 | 0.70% | 0.24% | 1.9% |
| 40 | 0.48 | 0.77 | 0.77% | 0.23% | 1.8% |
| 60 | 0.51 | 0.80 | 0.82% | 0.22% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.36 | 0.35 | 0.35 | 0.34 | 0.35 | 0.35 | 0.34 | 0.33 | 0.33 | 0.33 | 0.32 | 0.33 | 0.32 | 0.32 | 0.32 | 0.33 | 0.33 | 0.32 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | -0.73 | -1.03 | -0.68 | -1.17 | -0.73 | -1.03 |
| 2013 | -0.12 | -1.25 | -1.59 | -1.70 | -2.23 | -1.25 | -1.59 |
| 2014 | 0.58 | 0.14 | -0.21 | 0.20 | -0.32 | 0.14 | -0.21 |
| 2015 | 0.57 | 1.98 | 1.66 | 2.16 | 1.66 | 1.98 | 1.66 |
| 2016 | 0.20 | 1.00 | 0.65 | 1.12 | 0.57 | 1.00 | 0.65 |
| 2017 | 0.68 | 1.99 | 1.62 | 2.13 | 1.55 | 1.99 | 1.62 |
| 2018 | 0.63 | 1.61 | 1.31 | 1.75 | 1.29 | 1.61 | 1.31 |
| 2019 | 0.24 | -0.22 | -0.58 | 0.19 | -0.33 | -0.22 | -0.58 |
| 2020 | 0.16 | 0.93 | 0.70 | 0.24 | -0.11 | 0.93 | 0.70 |
| 2021 | 0.74 | 2.03 | 1.80 | 2.17 | 1.81 | 2.03 | 1.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.80

- Top 1% of name-days: -29% of the gross P&L (12% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 1.27% against 1.29%).
- Against the market: long side 0.55% a year (Sharpe 0.24), short side 0.75% (Sharpe 0.38; positive = its names lagged the market); long share 42%. Raw: long 8.42%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.12% | 0.67 | 0.03 |
| mid | 41% | 0.53% | 0.64 | 0.33 |
| high | 50% | 0.64% | 0.49 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.111% | 8.6% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.108% | -8.3% | 2478 |
| FTNT@2009-11-18 | FTNT | 0.077% | 6.0% | 2456 |
| VEEV@2013-10-16 | VEEV | 0.072% | 5.5% | 1826 |
| DPZ@2004-07-13 | DPZ | 0.067% | 5.2% | 2517 |
| KLAC@2004-01-02 | KLAC | 0.066% | 5.1% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.063% | 4.9% | 1543 |
| ANET@2014-06-06 | ANET | 0.062% | 4.8% | 1660 |
| WHR@2004-01-02 | WHR | -0.062% | -4.8% | 2517 |
| CVNA@2017-04-28 | CVNA | -0.061% | -4.7% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00258 | 99.8% | 0.2576% | 2.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00220 | 98.0% | 0.2158% | 1.7% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | -0.00288 | 55.4% | -0.1594% | -1.2% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00158 | -89.9% | 0.1420% | 1.1% | yes |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00266 | -52.5% | -0.1399% | -1.1% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00215 | 64.9% | 0.1397% | 1.1% |  |
| 2013-07-01 | ONXX@2004-01-02 | ONXX | -0.00267 | 51.3% | -0.1369% | -1.1% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | 0.00276 | 46.3% | 0.1279% | 1.0% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00150 | 81.6% | -0.1223% | -0.9% |  |
| 2020-03-19 | WEN@2004-01-02 | WEN | -0.00284 | 42.7% | -0.1211% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.78

- Top 1% of name-days: -30% of the gross P&L (11% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.33% against 1.30%).
- Against the market: long side 0.51% a year (Sharpe 0.20), short side 0.79% (Sharpe 0.38; positive = its names lagged the market); long share 39%. Raw: long 8.40%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.20% | 0.95 | 0.03 |
| mid | 39% | 0.51% | 0.59 | 0.33 |
| high | 45% | 0.59% | 0.42 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.101% | 7.8% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.085% | -6.5% | 2478 |
| FTNT@2009-11-18 | FTNT | 0.071% | 5.4% | 2456 |
| VEEV@2013-10-16 | VEEV | 0.066% | 5.0% | 1826 |
| DPZ@2004-07-13 | DPZ | 0.063% | 4.8% | 2515 |
| GME@2004-01-02 | GME | -0.062% | -4.8% | 1440 |
| MPWR@2004-11-19 | MPWR | 0.061% | 4.7% | 1543 |
| KLAC@2004-01-02 | KLAC | 0.059% | 4.6% | 2517 |
| DXCM@2005-04-14 | DXCM | 0.059% | 4.6% | 1984 |
| ANET@2014-06-06 | ANET | 0.059% | 4.6% | 1660 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00239 | 134.8% | -0.3223% | -2.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00307 | 99.8% | 0.3064% | 2.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00236 | 92.7% | -0.2187% | -1.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00216 | -89.9% | 0.1937% | 1.5% | yes |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00267 | 64.9% | 0.1731% | 1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00175 | 95.2% | -0.1671% | -1.3% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00305 | -52.5% | -0.1601% | -1.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00223 | 67.9% | -0.1514% | -1.2% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.00280 | 52.7% | -0.1473% | -1.1% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | 0.00261 | 55.9% | 0.1461% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.38 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **90,323**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
