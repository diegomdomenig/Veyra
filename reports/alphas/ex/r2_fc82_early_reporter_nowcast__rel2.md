# r2_fc82_early_reporter_nowcast__rel2

N = mean clipped (+-3) revenue_sue of the firm's 15 KNN peers (D10) whose latest released quarter ends within 45 days of its expected period end (at least 3), each dated at the peer's own release; held only from two sessions before the expected release date E_R to the release (the release leg; complement of __pre2).

Family FU-C, catalogue idea FC82; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.61 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.74 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 19% / 1% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.39 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.58 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.93% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.33% / 0.30% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 38% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.35 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.17 | -0.01 |
| residual Sharpe after momentum and reversal | 0.61 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.43 |
| rank IC x 100 | -0.03 | 0.02 |
| IC t-stat | -0.39 | 0.24 |
| P&L t-stat, gross, unsmoothed | 0.58 | -0.05 |
| Sharpe, gross, best-net half-life | 0.68 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.10 |
| best-net half-life | 40 | 40 |
| style R² | 0.36 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.68 | **0.61** | 0.20 | -0.02 | 0.15 |
| unsmoothed (h0) | 0.17 | 0.14 | 0.06 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.12 | 0.22 | 0.06 | -0.07 | 0.14 | 0.32 | 0.04 | 0.37 | -0.00 | -0.32 | -0.35 | -0.31 | -0.30 | 0.38 | 0.36 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | 0.17 | -4.18% | 5.42% | 43.0% |
| 2 | -0.56 | -0.06 | -3.02% | 2.58% | 20.5% |
| 5 | -0.68 | -0.11 | -2.38% | 1.83% | 14.5% |
| 10 | -0.56 | 0.01 | -1.87% | 1.70% | 13.5% |
| 20 | 0.32 | 0.66 | 0.81% | 0.62% | 4.9% |
| 40 | 0.39 | 0.68 | 0.93% | 0.43% | 3.4% |
| 60 | 0.31 | 0.58 | 0.73% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.01 | 0.07 | 0.09 | 0.06 | 0.14 | 0.03 | 0.00 | 0.09 | 0.13 | 0.03 | -0.03 | 0.06 | 0.14 | 0.14 | 0.08 | 0.02 | 0.09 | -0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 0.60 | 0.24 | -0.45 | -1.16 | 0.60 | 0.24 |
| 2013 | 0.07 | 0.92 | 0.49 | 0.95 | 0.03 | 0.92 | 0.49 |
| 2014 | 0.17 | 0.58 | 0.20 | 0.59 | -0.25 | 0.58 | 0.20 |
| 2015 | -0.13 | 0.53 | 0.25 | 0.45 | -0.22 | 0.53 | 0.25 |
| 2016 | 0.24 | -1.33 | -1.58 | 0.75 | 0.08 | -1.33 | -1.58 |
| 2017 | 0.09 | 1.43 | 1.12 | 0.28 | -0.63 | 1.43 | 1.12 |
| 2018 | 0.02 | 2.48 | 2.17 | 1.43 | 0.71 | 2.48 | 2.17 |
| 2019 | -0.11 | 0.41 | 0.11 | -0.85 | -1.32 | 0.41 | 0.11 |
| 2020 | -0.29 | 1.77 | 1.55 | -0.08 | -0.73 | 1.77 | 1.55 |
| 2021 | -0.21 | -0.28 | -0.55 | -0.84 | -1.54 | -0.28 | -0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.68

- Top 1% of name-days: 25% of the gross P&L (19% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.72% against 1.60%).
- Against the market: long side 1.33% a year (Sharpe 0.71), short side 0.30% (Sharpe 0.21; positive = its names lagged the market); long share 81%. Raw: long 9.17%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.17% | 0.12 | 0.32 |
| mid | 55% | 0.87% | 0.65 | 0.34 |
| high | 35% | 0.56% | 0.48 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARWR@2004-09-03 | ARWR | 0.107% | 6.7% | 1300 |
| KFRC@2004-01-02 | KFRC | -0.100% | -6.3% | 2372 |
| KEM@2010-06-22 |  | -0.095% | -5.9% | 798 |
| DXCM@2005-04-14 | DXCM | 0.084% | 5.3% | 2371 |
| ETSY@2015-04-16 | ETSY | 0.080% | 5.0% | 1365 |
| HUBS@2014-10-09 | HUBS | 0.078% | 4.9% | 1363 |
| AEGR@2010-10-22 | AEGR | -0.069% | -4.3% | 424 |
| CBIZ@2004-01-02 | CBZ | -0.067% | -4.2% | 2372 |
| ZAGG@2009-11-10 | ZAGG | 0.066% | 4.1% | 737 |
| ASF@2004-01-02 | NSP | -0.064% | -4.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00564 | 95.9% | -0.5412% | -3.4% |  |
| 2019-02-08 | QNST@2010-02-11 | QNST | -0.02568 | -20.3% | 0.5210% | 3.3% |  |
| 2017-11-02 | ZAGG@2009-11-10 | ZAGG | 0.02288 | 20.1% | 0.4590% | 2.9% |  |
| 2012-08-03 | OMPI@2006-12-14 | OMPI | 0.02316 | -18.6% | -0.4308% | -2.7% |  |
| 2012-03-09 | QSFT@2004-01-02 | QSFT | 0.01675 | 24.1% | 0.4033% | 2.5% |  |
| 2012-07-20 | FSL@2011-05-26 | FSL | -0.05854 | -6.5% | 0.3784% | 2.4% |  |
| 2017-11-09 | OSTK@2004-01-02 | OSTK | 0.01181 | 30.7% | 0.3623% | 2.3% |  |
| 2021-05-11 | TDSC@2004-01-02 | DDD | -0.00846 | 35.2% | -0.2980% | -1.9% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00448 | 65.0% | 0.2910% | 1.8% |  |
| 2021-03-01 | GRPN@2011-11-04 | GRPN | -0.00883 | 32.6% | -0.2874% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: 31% of the gross P&L (25% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 1.36% against 1.33%).
- Against the market: long side 3.16% a year (Sharpe 0.49), short side -1.82% (Sharpe -0.31; positive = its names lagged the market); long share 236%. Raw: long 7.51%, short -6.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -61% | -0.81% | -0.15 | 0.11 |
| mid | 132% | 1.76% | 0.37 | 0.12 |
| high | 28% | 0.38% | 0.09 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIG@2004-11-16 | SIG | 0.588% | 44.1% | 79 |
| AMBA@2012-10-10 | AMBA | -0.528% | -39.7% | 42 |
| NVAX@2004-01-02 | NVAX | 0.480% | 36.0% | 33 |
| BLOX@2012-04-20 |  | 0.424% | 31.8% | 21 |
| DXPE@2004-01-02 | DXPE | -0.392% | -29.4% | 104 |
| CIEN@2004-01-02 | CIEN | 0.390% | 29.2% | 56 |
| ABM@2004-01-02 | ABM | -0.377% | -28.3% | 45 |
| GCO@2004-01-02 | GCO | -0.361% | -27.1% | 69 |
| NUAN@2004-01-02 | NUAN | -0.351% | -26.3% | 106 |
| BWS@2004-01-02 | CAL | 0.326% | 24.5% | 25 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-09-06 | BLOX@2012-04-20 | BLOX | 0.23270 | 15.5% | 3.5988% | 27.0% |  |
| 2019-12-06 | GCO@2004-01-02 | GCO | -0.10575 | 32.3% | -3.4123% | -25.6% |  |
| 2020-03-06 | ASPS@2009-08-10 | ASPS | -0.10265 | -27.7% | 2.8419% | 21.4% |  |
| 2019-08-28 | PAHC@2014-04-11 | PAHC | -0.09004 | -31.1% | 2.8037% | 21.1% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | 0.05728 | 47.2% | 2.7044% | 20.3% |  |
| 2019-12-05 | HOME@2016-08-04 | HOME | 0.07461 | -35.9% | -2.6790% | -20.1% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | 0.06224 | 42.1% | 2.6189% | 19.7% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | -0.03970 | 58.3% | -2.3129% | -17.4% |  |
| 2020-03-03 | OMER@2009-10-08 | OMER | -0.04147 | 55.4% | -2.2961% | -17.3% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.07645 | 29.8% | 2.2814% | 17.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | -0.01 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **89,805**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
