# r2_xs110_hf_pressure_in_funding_stress__hi1

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; P on sessions with S > 1 only.

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.77 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.62 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 16% / 5% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 2.09 |
| IC t-stat (Newey-West, 10 lags) | 2.44 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 2.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.42 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 10% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.29 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.52 | 0.08 |
| residual Sharpe after momentum and reversal | 0.77 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.29 |
| rank IC x 100 | 0.46 | 0.04 |
| IC t-stat | 2.44 | 0.11 |
| P&L t-stat, gross, unsmoothed | 1.42 | 0.25 |
| Sharpe, gross, best-net half-life | 0.62 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | -0.07 |
| best-net half-life | 5 | 2 |
| style R² | 0.04 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.63 | **0.77** | -0.00 | -0.04 | 0.02 |
| unsmoothed (h0) | 0.52 | 0.63 | -0.00 | -0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.12 | -0.04 | -0.00 | 0.00 | -0.05 | 0.02 | 0.16 | -0.02 | 0.04 | -0.01 | -0.01 | -0.04 | -0.05 | -0.03 | 0.04 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.52 | -0.43% | 0.90% | 7.1% |
| 2 | 0.09 | 0.63 | 0.10% | 0.53% | 4.2% |
| 5 | 0.16 | 0.62 | 0.19% | 0.46% | 3.7% |
| 10 | 0.04 | 0.45 | 0.06% | 0.44% | 3.5% |
| 20 | -0.12 | 0.24 | -0.18% | 0.41% | 3.3% |
| 40 | -0.11 | 0.22 | -0.19% | 0.38% | 3.0% |
| 60 | 0.11 | 0.39 | 0.21% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.61 | 0.52 | 0.51 | 0.50 | 0.39 | 0.48 | 0.19 | 0.36 | 0.61 | 0.29 | 0.13 | 0.07 | 0.11 | 0.21 | 0.07 | 0.04 | -0.32 | -0.12 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -6.11 | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.24 | 0.07 | -1.02 | -0.08 | -2.62 | -1.12 | -2.05 |
| 2014 | 0.40 | 0.54 | -0.44 | 0.13 | -2.42 | 0.14 | -0.69 |
| 2015 | -0.13 | 0.92 | 0.10 | 0.35 | -1.01 | 0.47 | -0.11 |
| 2016 | 0.85 | 0.60 | 0.16 | 0.31 | -0.45 | 1.14 | 0.76 |
| 2017 | 0.78 | 0.87 | -0.07 | 0.69 | -0.85 | 1.79 | 1.22 |
| 2018 | 0.80 | 1.82 | 0.96 | 1.20 | -0.68 | 1.53 | 0.78 |
| 2019 | -1.38 | -1.11 | -1.63 | -0.97 | -1.70 | -0.42 | -0.89 |
| 2020 | 0.91 | 1.46 | 1.19 | 1.95 | 1.53 | 1.26 | 1.00 |
| 2021 | -1.22 | -0.45 | -0.76 | -0.71 | -1.17 | -0.30 | -0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.63

- Top 1% of name-days: -11% of the gross P&L (16% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 0.63% against 0.67%).
- Against the market: long side 0.28% a year (Sharpe 0.36), short side 0.40% (Sharpe 0.38; positive = its names lagged the market); long share 41%. Raw: long 2.30%, short -1.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.38% | 0.61 | 0.07 |
| mid | 20% | 0.13% | 0.20 | 0.06 |
| high | 23% | 0.16% | 0.34 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MPET@2004-01-02 | TELL | -0.031% | -4.6% | 141 |
| DXPE@2004-01-02 | DXPE | 0.030% | 4.4% | 436 |
| QDEL@2004-01-02 | QDEL | -0.029% | -4.3% | 460 |
| CWEI@2004-01-02 |  | -0.029% | -4.2% | 230 |
| GPRE@2006-03-15 | GPRE | 0.028% | 4.2% | 418 |
| SM@2004-01-02 | SM | 0.022% | 3.3% | 448 |
| PUMP@2017-03-17 | PUMP | 0.022% | 3.3% | 144 |
| SNTA@2007-02-06 | MDGL | 0.022% | 3.3% | 264 |
| CDIS@2004-01-02 | HLX | -0.022% | -3.2% | 401 |
| VVI@2004-01-02 | VVI | 0.022% | 3.2% | 460 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00203 | 108.0% | -0.2190% | -3.3% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00237 | 71.5% | 0.1694% | 2.5% |  |
| 2020-02-28 | MPET@2004-01-02 | TELL | 0.00304 | -51.0% | -0.1553% | -2.3% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00200 | 75.0% | 0.1499% | 2.2% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00184 | 81.6% | -0.1498% | -2.2% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | -0.00204 | -71.0% | 0.1450% | 2.2% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00192 | 69.6% | 0.1334% | 2.0% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00150 | 85.2% | -0.1281% | -1.9% |  |
| 2021-12-03 | ESPR@2013-06-26 | ESPR | 0.00307 | -41.5% | -0.1272% | -1.9% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.00268 | 46.8% | -0.1257% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: 19% of the gross P&L (16% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.44% against 0.49%).
- Against the market: long side 0.43% a year (Sharpe 0.61), short side 0.06% (Sharpe 0.07; positive = its names lagged the market); long share 87%. Raw: long 2.02%, short -1.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 0.33% | 0.59 | 0.04 |
| mid | 21% | 0.10% | 0.17 | 0.04 |
| high | 11% | 0.06% | 0.13 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MPET@2004-01-02 | TELL | -0.028% | -5.7% | 99 |
| TSRO@2012-06-28 | TSRO | -0.027% | -5.4% | 218 |
| QDEL@2004-01-02 | QDEL | -0.025% | -5.2% | 280 |
| GPRE@2006-03-15 | GPRE | 0.024% | 4.8% | 261 |
| NBL@2004-01-02 | NBL | -0.023% | -4.8% | 270 |
| ARWR@2004-09-03 | ARWR | 0.023% | 4.7% | 188 |
| APA@2004-01-02 | APA | -0.022% | -4.5% | 272 |
| VVI@2004-01-02 | VVI | 0.022% | 4.5% | 280 |
| CD@2004-01-02 | CAR | -0.020% | -4.2% | 280 |
| VNDA@2006-04-12 | VNDA | -0.020% | -4.1% | 269 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00196 | 108.0% | -0.2114% | -4.3% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00190 | 81.6% | -0.1549% | -3.2% |  |
| 2020-02-28 | MPET@2004-01-02 | TELL | 0.00296 | -51.0% | -0.1511% | -3.1% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00196 | 75.0% | 0.1465% | 3.0% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | -0.00198 | -71.0% | 0.1408% | 2.9% |  |
| 2021-12-03 | ESPR@2013-06-26 | ESPR | 0.00302 | -41.5% | -0.1253% | -2.6% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.00257 | 46.8% | -0.1204% | -2.5% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00164 | 73.1% | 0.1202% | 2.5% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00184 | 65.0% | 0.1195% | 2.4% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00171 | 69.6% | 0.1189% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.78 | 0.22 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **72,809**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
