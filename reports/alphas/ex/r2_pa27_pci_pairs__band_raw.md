# r2_pa27_pci_pairs__band_raw

Control for __band: the same pairs, the plain spread W(t-1) / sd(W).

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.06 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 11% / 6% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.53 |
| IC t-stat (Newey-West, 10 lags) | -1.47 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0020 / -1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.19 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 6.8% |
| cost-model cost a year | 2.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.44% / -0.26% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 48% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.81 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.78 | 0.81 |
| residual Sharpe after momentum and reversal | 1.06 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.76 |
| rank IC x 100 | -0.20 | -0.23 |
| IC t-stat | -1.47 | -1.55 |
| P&L t-stat, gross, unsmoothed | 2.19 | 2.38 |
| Sharpe, gross, best-net half-life | 0.46 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.22 |
| best-net half-life | 10 | 10 |
| style R² | 0.62 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.78 | **1.06** | -0.34 | 0.27 | 0.57 |
| unsmoothed (h0) | 0.78 | 1.06 | -0.34 | 0.27 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.24 | -0.11 | -0.06 | 0.07 | 0.08 | -0.70 | -0.14 | -0.27 | -0.27 | 0.31 | 0.34 | 0.27 | 0.25 | -0.24 | 0.62 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.78 | -0.83% | 2.52% | 20.0% |
| 2 | -0.04 | 0.61 | -0.09% | 1.35% | 10.7% |
| 5 | 0.02 | 0.54 | 0.06% | 1.04% | 8.2% |
| 10 | 0.03 | 0.46 | 0.07% | 0.86% | 6.8% |
| 20 | -0.07 | 0.25 | -0.20% | 0.63% | 5.0% |
| 40 | -0.03 | 0.22 | -0.09% | 0.48% | 3.8% |
| 60 | -0.02 | 0.21 | -0.05% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.20 | -0.22 | -0.24 | -0.25 | -0.26 | -0.26 | -0.26 | -0.30 | -0.28 | -0.25 | -0.24 | -0.26 | -0.28 | -0.27 | -0.27 | -0.29 | -0.26 | -0.30 | -0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.66 | 0.45 | 1.66 | 0.45 | 1.27 | 0.86 |
| 2013 | -0.18 | 0.74 | -1.61 | 0.74 | -1.61 | 1.02 | 0.10 |
| 2014 | -0.38 | -1.08 | -3.21 | -1.08 | -3.21 | -0.26 | -1.17 |
| 2015 | -0.82 | -0.69 | -2.17 | -0.69 | -2.17 | -1.15 | -1.71 |
| 2016 | 0.26 | 2.22 | 0.66 | 2.22 | 0.66 | 1.72 | 1.14 |
| 2017 | 0.02 | 1.29 | -0.51 | 1.29 | -0.51 | 1.11 | 0.31 |
| 2018 | -0.85 | -0.71 | -2.46 | -0.71 | -2.46 | -0.98 | -1.67 |
| 2019 | 0.20 | 1.34 | 0.06 | 1.34 | 0.06 | 1.41 | 0.92 |
| 2020 | -0.02 | 1.53 | 0.98 | 1.53 | 0.98 | 0.61 | 0.40 |
| 2021 | -0.29 | 0.73 | -0.46 | 0.73 | -0.46 | 0.21 | -0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.78

- Top 1% of name-days: 85% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.84% against 1.94%).
- Against the market: long side 1.64% a year (Sharpe 0.88), short side 0.30% (Sharpe 0.18; positive = its names lagged the market); long share 84%. Raw: long 9.52%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.72% | 0.77 | 0.28 |
| mid | 14% | 0.27% | 0.24 | 0.33 |
| high | 49% | 0.95% | 0.76 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APA@2004-01-02 | APA | 0.058% | 3.0% | 2366 |
| MUR@2004-01-02 | MUR | 0.054% | 2.8% | 2179 |
| MTDR@2012-02-02 | MTDR | -0.051% | -2.7% | 1784 |
| UAUA@2006-02-02 | UAL | 0.045% | 2.3% | 1608 |
| INSM@2004-01-02 | INSM | 0.040% | 2.0% | 1155 |
| GEVA@2011-11-04 | GEVA | 0.038% | 2.0% | 252 |
| RRC@2004-01-02 | RRC | -0.038% | -1.9% | 1902 |
| CLR@2007-05-15 | CLR | -0.037% | -1.9% | 2502 |
| RRR@2016-04-27 | RRR | -0.037% | -1.9% | 770 |
| VRX@2004-01-02 | BHC | 0.037% | 1.9% | 857 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00249 | 119.6% | 0.2978% | 1.5% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00305 | -82.8% | 0.2524% | 1.3% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00194 | 112.2% | 0.2178% | 1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00177 | 120.1% | -0.2124% | -1.1% |  |
| 2017-12-11 | ONCE@2015-01-30 | ONCE | -0.00489 | -35.0% | 0.1711% | 0.9% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00231 | -73.9% | 0.1710% | 0.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00197 | 83.0% | 0.1633% | 0.8% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.00225 | 72.0% | 0.1618% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00092 | 171.6% | 0.1577% | 0.8% |  |
| 2020-03-24 | AL@2011-04-19 | AL | -0.00338 | 45.4% | -0.1532% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | -0.19 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **68,952**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
