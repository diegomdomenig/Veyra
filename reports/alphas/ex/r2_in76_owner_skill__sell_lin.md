# r2_in76_owner_skill__sell_lin

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 63; x = sign x clip(SZ, -3, 3) x size; sales only (a sale by an owner with a bad record is a buy); score DEC(x, 60).

Family IN, catalogue idea IN76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.61 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.65 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 20% / 48% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.25 |
| IC t-stat (Newey-West, 10 lags) | -0.83 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 86% |
| event IC (scored names only), mean / t-stat | 0.0043 / 3.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.62 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / -0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.36 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.48 | 0.22 |
| residual Sharpe after momentum and reversal | 0.61 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.39 |
| rank IC x 100 | -0.09 | 0.03 |
| IC t-stat | -0.83 | 0.35 |
| P&L t-stat, gross, unsmoothed | 1.62 | 0.73 |
| Sharpe, gross, best-net half-life | 0.62 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.07 |
| best-net half-life | 40 | 20 |
| style R² | 0.39 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.63 | **0.61** | 0.18 | -0.04 | 0.26 |
| unsmoothed (h0) | 0.48 | 0.42 | 0.17 | -0.04 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | 0.17 | 0.06 | -0.03 | -0.09 | 0.48 | 0.07 | 0.45 | 0.00 | -0.28 | -0.33 | -0.23 | -0.28 | 0.23 | 0.39 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.48 | -0.22% | 0.74% | 5.9% |
| 2 | -0.06 | 0.45 | -0.09% | 0.56% | 4.5% |
| 5 | 0.01 | 0.47 | 0.02% | 0.49% | 3.9% |
| 10 | 0.11 | 0.54 | 0.18% | 0.43% | 3.4% |
| 20 | 0.24 | 0.63 | 0.38% | 0.37% | 3.0% |
| 40 | 0.26 | 0.62 | 0.40% | 0.32% | 2.5% |
| 60 | 0.18 | 0.53 | 0.28% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.10 | -0.10 | -0.09 | -0.08 | -0.09 | -0.07 | -0.08 | -0.11 | -0.10 | -0.09 | -0.10 | -0.10 | -0.12 | -0.11 | -0.10 | -0.09 | -0.12 | -0.12 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.52 | -0.89 | -1.32 | -0.67 | -1.33 | -0.59 | -1.00 |
| 2013 | -0.29 | 0.98 | 0.33 | 0.22 | -0.71 | 0.81 | 0.22 |
| 2014 | 0.16 | 0.38 | -0.17 | 0.46 | -0.43 | 0.30 | -0.21 |
| 2015 | 0.75 | 0.70 | 0.20 | 0.58 | -0.18 | 0.82 | 0.35 |
| 2016 | 0.23 | -0.26 | -0.70 | -0.25 | -0.97 | -0.47 | -0.86 |
| 2017 | -0.35 | 2.80 | 2.29 | 2.33 | 1.53 | 2.78 | 2.30 |
| 2018 | 0.05 | 0.65 | 0.25 | 0.17 | -0.45 | 0.64 | 0.27 |
| 2019 | -0.65 | 0.43 | -0.01 | 1.11 | 0.46 | 0.09 | -0.33 |
| 2020 | -0.21 | 1.36 | 1.10 | 1.35 | 0.97 | 1.43 | 1.19 |
| 2021 | -0.12 | 0.39 | 0.05 | -0.50 | -1.03 | 0.46 | 0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.63

- Top 1% of name-days: 5% of the gross P&L (20% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.02% against 1.00%).
- Against the market: long side 0.88% a year (Sharpe 0.51), short side 0.12% (Sharpe 0.10; positive = its names lagged the market); long share 88%. Raw: long 8.75%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.30% | 0.41 | 0.27 |
| mid | 45% | 0.46% | 0.51 | 0.32 |
| high | 25% | 0.25% | 0.24 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MPWR@2004-11-19 | MPWR | 0.115% | 11.5% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.098% | 9.8% | 2517 |
| FIVN@2014-04-04 | FIVN | 0.078% | 7.8% | 1300 |
| TWLO@2016-06-23 | TWLO | 0.069% | 6.9% | 1133 |
| LPSN@2004-01-02 | LPSN | 0.064% | 6.4% | 2517 |
| AMBA@2012-10-10 | AMBA | 0.061% | 6.1% | 2078 |
| LL@2007-11-09 | LL | -0.059% | -5.9% | 2075 |
| KFRC@2004-01-02 | KFRC | -0.058% | -5.8% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.057% | 5.7% | 1449 |
| FMI@2013-09-25 |  | 0.054% | 5.4% | 862 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.00261 | 69.1% | -0.1806% | -1.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00197 | -87.3% | 0.1722% | 1.7% | yes |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00211 | 81.1% | -0.1707% | -1.7% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | 0.00327 | 52.1% | 0.1706% | 1.7% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00321 | -52.5% | 0.1685% | 1.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00172 | -84.5% | 0.1454% | 1.5% | yes |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00231 | -61.9% | -0.1434% | -1.4% |  |
| 2012-07-19 | MLNX@2007-02-08 | MLNX | 0.00340 | 41.5% | 0.1411% | 1.4% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | 0.00354 | 39.6% | 0.1401% | 1.4% |  |
| 2017-03-07 | NMBL@2013-12-13 | NMBL | -0.00302 | 46.3% | -0.1397% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: -16% of the gross P&L (22% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.76% against 0.77%).
- Against the market: long side 0.48% a year (Sharpe 0.27), short side 0.28% (Sharpe 0.22; positive = its names lagged the market); long share 63%. Raw: long 8.36%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.26% | 0.34 | 0.28 |
| mid | 31% | 0.24% | 0.25 | 0.32 |
| high | 36% | 0.28% | 0.26 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MPWR@2004-11-19 | MPWR | 0.105% | 13.6% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.104% | 13.5% | 2517 |
| ABG@2004-01-02 | ABG | 0.074% | 9.6% | 2517 |
| FIVN@2014-04-04 | FIVN | 0.074% | 9.6% | 1300 |
| LPSN@2004-01-02 | LPSN | 0.069% | 9.0% | 2517 |
| Z@2011-07-20 | Z | -0.061% | -7.9% | 2391 |
| LGIH@2013-11-07 | LGIH | 0.061% | 7.9% | 1574 |
| TWLO@2016-06-23 | TWLO | 0.060% | 7.8% | 1133 |
| AMBA@2012-10-10 | AMBA | 0.060% | 7.8% | 2078 |
| ASGN@2004-01-02 | ASGN | -0.056% | -7.2% | 2412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00272 | -87.3% | 0.2374% | 3.1% | yes |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.00255 | 69.1% | -0.1763% | -2.3% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00327 | -52.5% | 0.1719% | 2.2% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | -0.00337 | -49.4% | 0.1665% | 2.2% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00254 | -61.9% | -0.1573% | -2.0% |  |
| 2020-05-06 | LPSN@2004-01-02 | LPSN | 0.00369 | 40.3% | 0.1488% | 1.9% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | 0.00283 | 52.1% | 0.1473% | 1.9% |  |
| 2019-10-30 | QUAD@2010-07-06 | QUAD | -0.00254 | -57.0% | 0.1449% | 1.9% |  |
| 2012-07-19 | MLNX@2007-02-08 | MLNX | 0.00336 | 41.5% | 0.1391% | 1.8% |  |
| 2019-08-08 | GTT@2013-06-17 | GTT | -0.00293 | -46.3% | 0.1357% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.00 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **87,859**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
