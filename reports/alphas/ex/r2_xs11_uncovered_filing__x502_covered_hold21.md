# r2_xs11_uncovered_filing__x502_covered_hold21

Complement of __x502_hold21: covered filings (hard items other than a bare 5.02), z0 held flat 21 sessions.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.63** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.57 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.64 / -0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 94% / 27% / 25% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.57 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 1.33% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.53 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.10 | -0.24 |
| residual Sharpe after momentum and reversal | 0.57 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.61 |
| rank IC x 100 | 0.02 | -0.01 |
| IC t-stat | 0.57 | -0.28 |
| P&L t-stat, gross, unsmoothed | -0.31 | -0.73 |
| Sharpe, gross, best-net half-life | 0.63 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.63 | **0.57** | 0.08 | 0.01 | 0.02 |
| unsmoothed (h0) | -0.10 | -0.04 | 0.07 | -0.16 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.11 | -0.11 | 0.04 | -0.01 | -0.13 | 0.12 | -0.03 | 0.06 | 0.14 | -0.05 | -0.03 | 0.04 | 0.00 | 0.01 | 0.07 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | -0.10 | -3.88% | 3.09% | 24.5% |
| 2 | -0.42 | 0.05 | -2.00% | 1.97% | 15.7% |
| 5 | -0.22 | 0.20 | -0.92% | 1.50% | 11.9% |
| 10 | -0.07 | 0.31 | -0.24% | 1.13% | 8.9% |
| 20 | 0.08 | 0.42 | 0.25% | 0.80% | 6.4% |
| 40 | 0.26 | 0.57 | 0.70% | 0.59% | 4.7% |
| 60 | 0.34 | 0.63 | 0.87% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.05 | 0.04 | 0.11 | 0.12 | 0.10 | 0.08 | 0.08 | 0.08 | 0.05 | 0.08 | 0.07 | 0.07 | 0.08 | 0.05 | 0.06 | -0.00 | -0.00 | 0.05 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 0.67 | 0.41 | -0.13 | -0.68 | 0.67 | 0.41 |
| 2013 | -0.15 | 0.85 | 0.49 | 0.56 | -0.35 | 0.85 | 0.49 |
| 2014 | 0.13 | 2.54 | 2.18 | 1.19 | 0.31 | 2.54 | 2.18 |
| 2015 | 0.02 | 0.49 | 0.17 | -0.33 | -1.03 | 0.49 | 0.17 |
| 2016 | 0.05 | 2.04 | 1.71 | 0.25 | -0.41 | 2.04 | 1.71 |
| 2017 | 0.00 | 3.07 | 2.74 | -0.07 | -0.78 | 3.07 | 2.74 |
| 2018 | 0.34 | 2.07 | 1.82 | 1.25 | 0.63 | 2.07 | 1.82 |
| 2019 | -0.01 | -1.53 | -1.87 | -0.75 | -1.34 | -1.53 | -1.87 |
| 2020 | 0.03 | -0.89 | -1.15 | -0.63 | -1.11 | -0.89 | -1.15 |
| 2021 | -0.06 | -1.55 | -1.82 | -1.38 | -1.92 | -1.55 | -1.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.63

- Top 1% of name-days: 94% of the gross P&L (27% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.57% against 1.64%).
- Against the market: long side 0.38% a year (Sharpe 0.17), short side 1.33% (Sharpe 0.56; positive = its names lagged the market); long share 22%. Raw: long 8.15%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.55% | 0.36 | 0.25 |
| mid | 43% | 0.70% | 0.42 | 0.34 |
| high | 24% | 0.38% | 0.25 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARNA@2004-01-02 | ARNA | 0.209% | 12.8% | 1308 |
| KEYW@2010-10-01 | KEYW | 0.194% | 11.9% | 462 |
| IMMU@2004-01-02 |  | 0.164% | 10.0% | 926 |
| TRWH@2019-03-29 | BALY | -0.138% | -8.4% | 442 |
| WLL@2004-01-02 | WLL | -0.135% | -8.3% | 1971 |
| BYND@2019-05-02 | BYND | 0.117% | 7.2% | 421 |
| FEAC@2020-04-27 | SKLZ | -0.113% | -6.9% | 146 |
| SLS@2004-01-02 | IIN | 0.110% | 6.8% | 437 |
| WDC@2004-01-02 | WDC | -0.108% | -6.6% | 2517 |
| PLUG@2004-01-02 | PLUG | 0.103% | 6.3% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.03394 | 35.5% | 1.2062% | 7.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00596 | 199.7% | 1.1903% | 7.3% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | 0.02488 | 26.0% | 0.6470% | 4.0% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00933 | -68.8% | -0.6419% | -3.9% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00799 | -75.9% | 0.6066% | 3.7% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | 0.02064 | 28.7% | 0.5925% | 3.6% |  |
| 2020-03-17 | NVTL@2004-01-02 | INSG | -0.02688 | 20.3% | -0.5468% | -3.3% |  |
| 2016-02-04 | SPSC@2010-04-22 | SPSC | -0.02564 | -20.2% | 0.5191% | 3.2% |  |
| 2020-03-12 | NVTL@2004-01-02 | INSG | -0.03047 | -16.4% | 0.5006% | 3.1% |  |
| 2020-03-13 | NVTL@2004-01-02 | INSG | -0.02935 | 17.0% | -0.4987% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: -72% of the gross P&L (14% of the absolute contributions); top 10 names: 170%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.91% against -0.54%).
- Against the market: long side -2.11% a year (Sharpe -0.49), short side 1.58% (Sharpe 0.35; positive = its names lagged the market); long share 396%. Raw: long 5.69%, short -6.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | -0.02% | -0.01 | 0.23 |
| mid | -14% | 0.08% | 0.02 | 0.33 |
| high | 110% | -0.60% | -0.18 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VVUS@2004-01-02 | VVUS | 0.392% | -72.1% | 148 |
| MNTA@2004-06-22 | MNTA | -0.312% | 57.4% | 187 |
| PCG@2004-01-02 | PCG | -0.292% | 53.7% | 502 |
| SAVE@2011-05-26 | SAVE | -0.292% | 53.7% | 211 |
| IMMU@2004-01-02 | IMMU | 0.280% | -51.4% | 236 |
| PRTA@2012-12-21 | PRTA | -0.253% | 46.6% | 105 |
| SPWRA@2008-09-30 | SPWR | -0.240% | 44.1% | 439 |
| RETA@2016-05-26 | RETA | 0.237% | -43.6% | 68 |
| CVM@2004-01-02 | CVM | -0.223% | 41.0% | 132 |
| RUTH@2005-08-09 | RUTH | -0.220% | 40.5% | 50 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.04817 | 77.5% | 3.7352% | -68.7% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.03114 | -68.8% | -2.1419% | 39.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.02439 | 74.6% | -1.8192% | 33.5% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.03070 | 57.0% | 1.7498% | -32.2% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | 0.05291 | 27.9% | 1.4784% | -27.2% |  |
| 2020-03-24 | RUTH@2005-08-09 | RUTH | -0.03051 | 43.0% | -1.3115% | 24.1% |  |
| 2020-03-24 | CHEF@2011-07-28 | CHEF | 0.02351 | 55.2% | 1.2981% | -23.9% |  |
| 2019-10-07 | AKCA@2017-07-14 | AKCA | -0.04050 | 31.3% | -1.2690% | 23.3% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.02150 | -54.2% | 1.1644% | -21.4% |  |
| 2015-08-28 | ARIA@2004-01-02 | ARIA | -0.02556 | 41.7% | -1.0658% | 19.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.04 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **18,286**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
