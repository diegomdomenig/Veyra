# r2_an33_pt_rev_net_of_price__ctrl_dT

Control (doubt test): the raw revision dT on the main's items (route (c) with gapP), no price adjustment.

Family AN, catalogue idea AN33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.52 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.61 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -18% / 27% / 44% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 3.08 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | 0.0079 / 3.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 2.06% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.29% / 0.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.44 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.30 | 0.15 |
| residual Sharpe after momentum and reversal | 0.52 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.49 |
| rank IC x 100 | 0.24 | 0.29 |
| IC t-stat | 3.08 | 3.09 |
| P&L t-stat, gross, unsmoothed | 0.97 | 0.51 |
| Sharpe, gross, best-net half-life | 0.57 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.33 |
| best-net half-life | 60 | 40 |
| style R² | 0.70 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.57 | **0.52** | 0.88 | -0.05 | 0.68 |
| unsmoothed (h0) | 0.30 | 0.22 | 0.74 | -0.19 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.16 | 0.14 | 0.04 | -0.06 | -0.03 | 0.80 | 0.01 | 0.35 | 0.16 | -0.35 | -0.34 | -0.26 | -0.24 | 0.23 | 0.70 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.30 | -0.31% | 1.63% | 13.0% |
| 2 | -0.02 | 0.24 | -0.13% | 1.13% | 9.0% |
| 5 | 0.03 | 0.26 | 0.17% | 0.91% | 7.2% |
| 10 | 0.07 | 0.27 | 0.37% | 0.75% | 5.9% |
| 20 | 0.24 | 0.41 | 1.22% | 0.60% | 4.8% |
| 40 | 0.42 | 0.57 | 2.06% | 0.48% | 3.8% |
| 60 | 0.43 | 0.57 | 2.06% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.23 | 0.24 | 0.23 | 0.24 | 0.23 | 0.23 | 0.22 | 0.23 | 0.23 | 0.24 | 0.25 | 0.24 | 0.25 | 0.24 | 0.25 | 0.24 | 0.25 | 0.25 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 0.35 | 0.18 | 0.79 | 0.37 | 0.41 | 0.24 |
| 2013 | 0.40 | 1.59 | 1.36 | 1.62 | 1.13 | 1.65 | 1.43 |
| 2014 | 0.23 | 1.04 | 0.83 | 1.52 | 1.08 | 1.07 | 0.86 |
| 2015 | 0.28 | 1.62 | 1.48 | 1.00 | 0.67 | 1.57 | 1.43 |
| 2016 | -0.16 | -1.16 | -1.34 | -0.99 | -1.35 | -1.16 | -1.33 |
| 2017 | -0.08 | 1.17 | 1.01 | -0.81 | -1.11 | 1.13 | 0.97 |
| 2018 | 0.25 | 1.02 | 0.87 | 0.04 | -0.34 | 0.86 | 0.72 |
| 2019 | 0.03 | -1.06 | -1.20 | -0.03 | -0.38 | -0.99 | -1.12 |
| 2020 | 0.53 | 0.57 | 0.46 | 0.25 | -0.01 | 0.62 | 0.52 |
| 2021 | 0.54 | 1.34 | 1.17 | 0.76 | 0.34 | 1.39 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.57

- Top 1% of name-days: -18% of the gross P&L (27% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 2.88% against 2.79%).
- Against the market: long side 2.07% a year (Sharpe 0.60), short side 0.76% (Sharpe 0.23; positive = its names lagged the market); long share 73%. Raw: long 9.92%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.24% | 0.14 | 0.17 |
| mid | 50% | 1.41% | 0.65 | 0.32 |
| high | 41% | 1.14% | 0.38 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMD@2004-01-02 | AMD | 0.224% | 8.0% | 1532 |
| TGTX@2013-05-30 | TGTX | 0.218% | 7.8% | 1308 |
| VSI@2009-10-28 | VSI | 0.164% | 5.9% | 1469 |
| INHX@2004-06-04 |  | 0.160% | 5.7% | 40 |
| NVDA@2004-01-02 | NVDA | 0.159% | 5.7% | 2517 |
| FOSL@2004-01-02 | FOSL | -0.150% | -5.4% | 2053 |
| SHOP@2015-05-21 | SHOP | 0.115% | 4.1% | 1324 |
| TROX@2012-06-18 | TROX | 0.114% | 4.1% | 411 |
| SQ@2015-11-19 | SQ | 0.111% | 4.0% | 1279 |
| CLVS@2011-11-16 | CLVS | 0.109% | 3.9% | 1913 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.01081 | 140.1% | 1.5149% | 5.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.01604 | 87.7% | -1.4071% | -5.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00811 | 145.0% | 1.1759% | 4.2% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.01772 | -55.7% | -0.9874% | -3.5% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.01863 | 52.5% | 0.9782% | 3.5% |  |
| 2015-11-04 | FBST@2004-01-02 | EFOI | 0.02192 | 37.0% | 0.8109% | 2.9% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.01888 | -41.8% | -0.7896% | -2.8% |  |
| 2015-08-14 | AAVL@2014-07-31 | AAVL | -0.02755 | -27.6% | 0.7610% | 2.7% |  |
| 2017-08-09 | VSI@2009-10-28 | VSI | -0.02019 | -36.5% | 0.7360% | 2.6% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.01436 | 50.0% | -0.7187% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: -37% of the gross P&L (22% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 1.55% against 1.56%).
- Against the market: long side 1.43% a year (Sharpe 0.40), short side 0.15% (Sharpe 0.04; positive = its names lagged the market); long share 90%. Raw: long 9.09%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.14% | -0.07 | 0.14 |
| mid | -7% | -0.11% | -0.04 | 0.29 |
| high | 116% | 1.82% | 0.52 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATW@2004-01-02 | ATW | -0.384% | -24.6% | 402 |
| FSLR@2006-11-17 | FSLR | 0.292% | 18.7% | 1104 |
| AMD@2004-01-02 | AMD | 0.266% | 17.0% | 806 |
| TROX@2012-06-18 | TROX | 0.229% | 14.7% | 135 |
| NCMI@2007-02-08 | NCMI | 0.220% | 14.1% | 305 |
| CLVS@2011-11-16 | CLVS | 0.213% | 13.6% | 349 |
| ACOR@2006-02-10 | ACOR | -0.205% | -13.1% | 151 |
| WLL@2004-01-02 | WLL | 0.202% | 12.9% | 738 |
| FOSL@2004-01-02 | FOSL | -0.200% | -12.8% | 316 |
| GPRO@2014-06-26 | GPRO | 0.182% | 11.6% | 333 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-10-03 | ZYNE@2015-08-05 | ZYNE | -0.15318 | 12.5% | -1.9214% | -12.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01624 | 97.6% | -1.5857% | -10.2% |  |
| 2017-09-29 | ZYNE@2015-08-05 | ZYNE | -0.13571 | -11.4% | 1.5526% | 9.9% |  |
| 2017-05-05 | NCMI@2007-02-08 | NCMI | -0.05636 | -26.1% | 1.4690% | 9.4% |  |
| 2017-04-10 | SPWRA@2008-09-30 | SPWR | -0.08369 | 14.3% | -1.1936% | -7.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00851 | 140.1% | 1.1924% | 7.6% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.02223 | 50.0% | -1.1125% | -7.1% |  |
| 2017-11-10 | FOSL@2004-01-02 | FOSL | -0.06853 | 16.2% | -1.1100% | -7.1% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | -0.03142 | 34.4% | -1.0823% | -6.9% |  |
| 2017-11-02 | FNSR@2004-01-02 | FNSR | -0.07449 | -14.2% | 1.0588% | 6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.25 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **91,723**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
