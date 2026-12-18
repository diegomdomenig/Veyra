# r2_xs110_hf_pressure_in_funding_stress__neg_s1

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; losing HF holders' pressure (OW46's neg cut, w = 21) on sessions with S > 1 only: the forced-selling reading.

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.69 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.54 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 16% / -1% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.67 |
| IC t-stat (Newey-West, 10 lags) | 1.96 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 1.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / 0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 10% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.24 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.37 | -0.04 |
| residual Sharpe after momentum and reversal | 0.69 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.24 |
| rank IC x 100 | 0.41 | -0.08 |
| IC t-stat | 1.96 | -0.24 |
| P&L t-stat, gross, unsmoothed | 1.01 | -0.10 |
| Sharpe, gross, best-net half-life | 0.55 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | -0.13 |
| best-net half-life | 5 | 2 |
| style R² | 0.04 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.56 | **0.69** | -0.01 | -0.04 | 0.02 |
| unsmoothed (h0) | 0.37 | 0.48 | -0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.13 | -0.08 | 0.01 | -0.00 | -0.08 | -0.02 | 0.16 | -0.05 | 0.04 | 0.01 | 0.01 | 0.00 | -0.01 | -0.05 | 0.04 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | 0.37 | -0.62% | 0.94% | 7.5% |
| 2 | -0.01 | 0.56 | -0.01% | 0.56% | 4.4% |
| 5 | 0.08 | 0.55 | 0.10% | 0.48% | 3.8% |
| 10 | -0.01 | 0.41 | -0.01% | 0.46% | 3.6% |
| 20 | -0.30 | 0.07 | -0.45% | 0.43% | 3.4% |
| 40 | -0.35 | -0.02 | -0.61% | 0.39% | 3.1% |
| 60 | -0.14 | 0.15 | -0.27% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.49 | 0.37 | 0.57 | 0.47 | 0.62 | 0.52 | 0.35 | 0.26 | 0.74 | 0.39 | 0.10 | 0.25 | 0.08 | 0.24 | 0.27 | 0.09 | -0.36 | -0.06 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -5.19 | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.15 | 0.59 | -0.50 | 1.36 | -1.20 | -0.05 | -0.96 |
| 2014 | 0.61 | 1.37 | 0.47 | -0.38 | -2.67 | 0.90 | 0.16 |
| 2015 | -0.21 | 1.23 | 0.31 | 0.35 | -1.19 | 0.60 | -0.05 |
| 2016 | 1.05 | 0.60 | 0.17 | 0.38 | -0.40 | 1.12 | 0.75 |
| 2017 | 1.89 | -0.03 | -0.93 | 0.17 | -1.80 | 1.58 | 1.07 |
| 2018 | 0.62 | 0.72 | -0.26 | 0.04 | -2.02 | 0.22 | -0.61 |
| 2019 | -1.45 | -1.12 | -1.65 | -1.03 | -1.76 | -0.59 | -1.07 |
| 2020 | 0.70 | 1.42 | 1.13 | 1.93 | 1.48 | 1.14 | 0.87 |
| 2021 | -1.35 | -0.50 | -0.79 | -0.72 | -1.17 | -0.35 | -0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.56

- Top 1% of name-days: 28% of the gross P&L (16% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.56% against 0.59%).
- Against the market: long side 0.14% a year (Sharpe 0.19), short side 0.46% (Sharpe 0.41; positive = its names lagged the market); long share 23%. Raw: long 2.16%, short -1.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.33% | 0.54 | 0.07 |
| mid | 17% | 0.10% | 0.15 | 0.06 |
| high | 26% | 0.16% | 0.34 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.031% | -5.2% | 230 |
| GPRE@2006-03-15 | GPRE | 0.030% | 5.1% | 418 |
| MPET@2004-01-02 | TELL | -0.027% | -4.5% | 141 |
| DXPE@2004-01-02 | DXPE | 0.026% | 4.4% | 436 |
| CDIS@2004-01-02 | HLX | -0.025% | -4.2% | 401 |
| QDEL@2004-01-02 | QDEL | -0.025% | -4.2% | 460 |
| SM@2004-01-02 | SM | 0.025% | 4.2% | 448 |
| TSRO@2012-06-28 | TSRO | -0.024% | -4.1% | 346 |
| VVI@2004-01-02 | VVI | 0.023% | 3.9% | 460 |
| PUMP@2017-03-17 | PUMP | 0.023% | 3.9% | 144 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00204 | 108.0% | -0.2200% | -3.7% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00189 | 81.6% | -0.1540% | -2.6% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.00298 | 50.6% | -0.1506% | -2.5% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00200 | 75.0% | 0.1499% | 2.5% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | -0.00204 | -71.0% | 0.1449% | 2.4% |  |
| 2020-02-28 | MPET@2004-01-02 | TELL | 0.00278 | -51.0% | -0.1416% | -2.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00139 | 92.5% | 0.1284% | 2.2% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00151 | 85.2% | -0.1283% | -2.2% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.00268 | 46.8% | -0.1256% | -2.1% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | -0.00228 | -54.9% | 0.1251% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: 13% of the gross P&L (16% of the absolute contributions); top 10 names: -39%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.30% against 0.34%).
- Against the market: long side 0.41% a year (Sharpe 0.63), short side -0.06% (Sharpe -0.07; positive = its names lagged the market); long share 119%. Raw: long 2.00%, short -1.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 0.26% | 0.47 | 0.04 |
| mid | 8% | 0.03% | 0.05 | 0.04 |
| high | 16% | 0.05% | 0.13 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MPET@2004-01-02 | TELL | -0.026% | -7.5% | 99 |
| GPRE@2006-03-15 | GPRE | 0.025% | 7.3% | 261 |
| TSRO@2012-06-28 | TSRO | -0.025% | -7.2% | 218 |
| QDEL@2004-01-02 | QDEL | -0.024% | -6.9% | 280 |
| VVI@2004-01-02 | VVI | 0.024% | 6.8% | 280 |
| APA@2004-01-02 | APA | -0.023% | -6.6% | 272 |
| EPZM@2013-05-31 | EPZM | -0.022% | -6.5% | 229 |
| CWEI@2004-01-02 |  | -0.022% | -6.4% | 127 |
| NBL@2004-01-02 | NBL | -0.022% | -6.4% | 270 |
| CD@2004-01-02 | CAR | -0.021% | -6.2% | 280 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00201 | 108.0% | -0.2169% | -6.3% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00185 | 81.6% | -0.1513% | -4.4% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00196 | 75.0% | 0.1465% | 4.3% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.00280 | 50.6% | -0.1416% | -4.1% |  |
| 2020-02-28 | MPET@2004-01-02 | TELL | 0.00277 | -51.0% | -0.1415% | -4.1% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | -0.00198 | -71.0% | 0.1407% | 4.1% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.00185 | 67.1% | 0.1243% | 3.6% |  |
| 2021-12-03 | ESPR@2013-06-26 | ESPR | 0.00297 | -41.5% | -0.1231% | -3.6% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.00437 | 27.8% | -0.1215% | -3.5% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.00257 | 46.8% | -0.1205% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.74 | 0.18 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **72,704**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
