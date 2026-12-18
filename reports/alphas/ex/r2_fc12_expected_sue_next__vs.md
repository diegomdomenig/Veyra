# r2_fc12_expected_sue_next__vs

The main score sized by inverse volatility.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.35 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.53 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 25% / 46% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.27 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 2.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.48 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -1.16 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 12.0% |
| cost-model cost a year | 3.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.54% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.26 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.17 | -0.02 |
| residual Sharpe after momentum and reversal | 0.35 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.26 |
| rank IC x 100 | 0.12 | 0.13 |
| IC t-stat | 2.27 | 2.25 |
| P&L t-stat, gross, unsmoothed | 0.48 | -0.05 |
| Sharpe, gross, best-net half-life | 0.54 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.43 |
| best-net half-life | 5 | 5 |
| style R² | 0.17 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.54 | **0.35** | 0.19 | 0.06 | 0.15 |
| unsmoothed (h0) | 0.17 | 0.10 | 0.17 | 0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.09 | -0.03 | 0.00 | 0.01 | -0.03 | 0.32 | -0.11 | 0.05 | 0.13 | -0.13 | -0.13 | 0.02 | -0.04 | 0.17 | 0.17 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | 0.17 | -3.45% | 4.03% | 31.9% |
| 2 | -0.31 | 0.43 | -1.12% | 2.42% | 19.2% |
| 5 | -0.24 | 0.54 | -0.54% | 1.51% | 12.0% |
| 10 | -0.37 | 0.37 | -0.58% | 0.91% | 7.2% |
| 20 | -0.40 | 0.21 | -0.55% | 0.59% | 4.7% |
| 40 | -0.49 | 0.04 | -0.66% | 0.47% | 3.7% |
| 60 | -0.49 | 0.01 | -0.67% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.10 | 0.10 | 0.10 | 0.13 | 0.14 | 0.12 | 0.13 | 0.13 | 0.10 | 0.13 | 0.15 | 0.15 | 0.13 | 0.15 | 0.16 | 0.17 | 0.17 | 0.13 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.34 | 0.32 | 0.08 | -0.90 | 1.34 | 0.32 |
| 2013 | 0.14 | 0.14 | -0.90 | -1.31 | -2.70 | 0.14 | -0.90 |
| 2014 | 0.05 | -0.14 | -1.17 | -0.40 | -1.53 | -0.14 | -1.17 |
| 2015 | 0.36 | 1.05 | 0.28 | 0.29 | -0.58 | 1.05 | 0.28 |
| 2016 | 0.06 | 1.19 | 0.40 | 1.43 | 0.53 | 1.19 | 0.40 |
| 2017 | 0.34 | 0.76 | -0.24 | 1.17 | 0.19 | 0.76 | -0.24 |
| 2018 | -0.11 | 1.83 | 0.98 | 0.68 | -0.21 | 1.83 | 0.98 |
| 2019 | -0.32 | 0.47 | -0.31 | 0.06 | -0.87 | 0.47 | -0.31 |
| 2020 | 0.25 | -0.85 | -1.29 | -1.20 | -1.86 | -0.85 | -1.29 |
| 2021 | 0.27 | 0.87 | 0.09 | 0.90 | -0.05 | 0.87 | 0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.54

- Top 1% of name-days: 45% of the gross P&L (25% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.18% against 1.22%).
- Against the market: long side 0.67% a year (Sharpe 0.29), short side 0.54% (Sharpe 0.26; positive = its names lagged the market); long share 56%. Raw: long 8.46%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 0.75% | 0.60 | 0.27 |
| mid | 44% | 0.54% | 0.42 | 0.30 |
| high | -6% | -0.07% | -0.05 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTRN@2005-05-18 | CTRN | 0.113% | 9.3% | 1420 |
| ZUMZ@2005-05-06 | ZUMZ | 0.112% | 9.2% | 1921 |
| ULTA@2007-10-25 | ULTA | 0.099% | 8.1% | 1949 |
| ACN@2004-01-02 | ACN | 0.086% | 7.0% | 2270 |
| SAIC@2013-09-30 | SAIC | -0.080% | -6.6% | 1459 |
| LAKE@2004-01-02 | LAKE | 0.079% | 6.5% | 442 |
| FTN@2004-01-02 | FHN | 0.077% | 6.3% | 2384 |
| DKS@2004-01-02 | DKS | -0.076% | -6.2% | 2135 |
| SAI@2006-10-13 | LDOS | 0.075% | 6.1% | 2050 |
| KFY@2004-01-02 | KFY | 0.075% | 6.1% | 2043 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-28 | CMTL@2004-01-02 | CMTL | 0.02960 | -17.4% | -0.5150% | -4.2% |  |
| 2016-06-16 | KFY@2004-01-02 | KFY | -0.02623 | -19.1% | 0.5014% | 4.1% |  |
| 2013-09-18 | ADBE@2004-01-02 | ADBE | -0.05334 | 9.2% | -0.4920% | -4.0% |  |
| 2021-12-07 | AVAV@2007-01-23 | AVAV | -0.01750 | -27.5% | 0.4810% | 3.9% |  |
| 2014-03-27 | SAI@2006-10-13 | LDOS | -0.02520 | -18.4% | 0.4639% | 3.8% |  |
| 2017-09-26 | RHAT@2004-01-02 | RHT | 0.11037 | 4.1% | 0.4498% | 3.7% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | 0.01066 | 42.1% | 0.4486% | 3.7% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00512 | 85.2% | 0.4357% | 3.6% |  |
| 2020-12-03 | SPLK@2012-04-19 | SPLK | -0.01788 | -23.3% | 0.4158% | 3.4% |  |
| 2019-06-05 | GME@2004-01-02 | GME | -0.01143 | -35.5% | 0.4064% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: 52% of the gross P&L (29% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.85% against 0.80%).
- Against the market: long side 0.28% a year (Sharpe 0.07), short side 0.47% (Sharpe 0.12; positive = its names lagged the market); long share 37%. Raw: long 8.26%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 194% | 1.55% | 0.54 | 0.25 |
| mid | -8% | -0.06% | -0.02 | 0.27 |
| high | -86% | -0.69% | -0.26 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DSW@2005-06-29 | DBI | -0.550% | -68.9% | 402 |
| LE@2014-04-07 | LE | 0.292% | 36.6% | 361 |
| ZUMZ@2005-05-06 | ZUMZ | 0.265% | 33.2% | 544 |
| ANF@2004-01-02 | ANF | -0.253% | -31.6% | 623 |
| VRNT@2004-01-02 | VRNT | 0.249% | 31.2% | 552 |
| PLAB@2004-01-02 | PLAB | -0.234% | -29.3% | 390 |
| KFY@2004-01-02 | KFY | 0.219% | 27.4% | 542 |
| MOV@2004-01-02 | MOV | -0.198% | -24.8% | 490 |
| GIII@2004-01-02 | GIII | 0.197% | 24.7% | 522 |
| RAH@2004-01-02 |  | 0.193% | 24.2% | 25 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-27 | RAH@2004-01-02 | RAH | 0.07818 | 26.4% | 2.0672% | 25.9% |  |
| 2020-03-18 | RSC@2004-01-02 | REX | -0.05026 | -34.4% | 1.7263% | 21.6% |  |
| 2018-12-13 | MW@2004-01-02 | TLRD | -0.05300 | -29.8% | 1.5815% | 19.8% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.03898 | -39.9% | -1.5553% | -19.5% |  |
| 2020-03-17 | DSW@2005-06-29 | DBI | 0.04872 | -31.4% | -1.5312% | -19.2% |  |
| 2019-12-11 | PLAB@2004-01-02 | PLAB | -0.07445 | 20.4% | -1.5163% | -19.0% |  |
| 2020-03-18 | SIG@2004-11-16 | SIG | 0.04257 | -33.0% | -1.4059% | -17.6% |  |
| 2021-12-07 | AVAV@2007-01-23 | AVAV | -0.04988 | -27.5% | 1.3707% | 17.2% |  |
| 2016-12-22 | RHAT@2004-01-02 | RHT | 0.08016 | -13.9% | -1.1131% | -14.0% |  |
| 2016-06-16 | KFY@2004-01-02 | KFY | -0.05643 | -19.1% | 1.0787% | 13.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.12 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **61,980**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
