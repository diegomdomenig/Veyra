# r2_pa27_pci_pairs__dm5_1530

Minus the change of M^ from the close of t-5 to 15:30 of t over its in-window sd (the AR state's recent move).

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.60** |
| Sharpe, gross, unsmoothed | 1.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.51 / 1.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.66 / 1.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.53 |
| IC t-stat (Newey-West, 10 lags) | 4.01 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 4.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.17 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.89 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -1.56 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 16.2% |
| cost-model cost a year | 5.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / 0.89% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.60 | 1.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.60 | 1.50 |
| residual Sharpe after momentum and reversal | 1.51 | 1.50 |
| Sharpe, gross, returns clipped at ±30% | 1.66 | 1.55 |
| rank IC x 100 | 0.43 | 0.45 |
| IC t-stat | 4.01 | 3.82 |
| P&L t-stat, gross, unsmoothed | 4.17 | 4.02 |
| Sharpe, gross, best-net half-life | 1.14 | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.11 |
| best-net half-life | 20 | 20 |
| style R² | 0.38 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.60 | **1.51** | 0.03 | 0.46 | 0.56 |
| unsmoothed (h0) | 1.60 | 1.51 | 0.03 | 0.46 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.27 | 0.00 | -0.07 | 0.05 | 0.20 | -0.22 | -0.48 | -0.03 | -0.26 | 0.13 | 0.22 | 0.14 | 0.18 | -0.01 | 0.38 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.89 | 1.60 | -4.35% | 7.78% | 61.7% |
| 2 | -0.75 | 1.49 | -1.60% | 4.52% | 35.8% |
| 5 | -0.35 | 1.46 | -0.70% | 3.38% | 26.8% |
| 10 | -0.13 | 1.36 | -0.26% | 2.68% | 21.3% |
| 20 | -0.01 | 1.14 | -0.02% | 2.04% | 16.2% |
| 40 | -0.12 | 0.74 | -0.26% | 1.54% | 12.3% |
| 60 | -0.12 | 0.61 | -0.25% | 1.32% | 10.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.09 | 0.12 | 0.08 | 0.04 | -0.03 | -0.05 | 0.02 | 0.03 | 0.02 | 0.04 | 0.03 | 0.03 | 0.01 | 0.06 | 0.09 | 0.10 | 0.02 | -0.07 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 2.94 | -3.23 | 2.94 | -3.23 | 2.50 | 1.30 |
| 2013 | 0.59 | 3.21 | -4.93 | 3.21 | -4.93 | 1.38 | -0.44 |
| 2014 | 0.20 | 0.03 | -6.27 | 0.03 | -6.27 | -1.15 | -2.57 |
| 2015 | 0.68 | 3.49 | -2.95 | 3.49 | -2.95 | 0.06 | -1.49 |
| 2016 | 0.26 | 1.48 | -3.70 | 1.48 | -3.70 | 2.53 | 0.96 |
| 2017 | 0.69 | 3.51 | -3.02 | 3.51 | -3.02 | 0.83 | -0.82 |
| 2018 | 0.02 | 1.03 | -5.53 | 1.03 | -5.53 | -1.20 | -2.88 |
| 2019 | -0.02 | 0.12 | -5.29 | 0.12 | -5.29 | 0.65 | -0.91 |
| 2020 | 1.06 | 2.51 | 1.06 | 2.51 | 1.06 | 2.65 | 2.05 |
| 2021 | 0.26 | 1.20 | -1.72 | 1.20 | -1.72 | 1.56 | 0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.60

- Top 1% of name-days: 36% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.66 (return a year 3.64% against 3.68%).
- Against the market: long side 2.26% a year (Sharpe 1.34), short side 1.43% (Sharpe 0.93; positive = its names lagged the market); long share 61%. Raw: long 10.14%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 1.56% | 1.58 | 0.28 |
| mid | 25% | 0.91% | 0.79 | 0.33 |
| high | 33% | 1.22% | 1.20 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.078% | -2.1% | 1105 |
| SAH@2004-01-02 | SAH | 0.051% | 1.4% | 2349 |
| CENX@2004-01-02 | CENX | 0.046% | 1.3% | 1254 |
| GCO@2004-01-02 | GCO | 0.043% | 1.2% | 2265 |
| MTW@2004-01-02 | MTW | 0.041% | 1.1% | 2366 |
| PBCT@2007-05-14 | PBCT | 0.037% | 1.0% | 2517 |
| TSRO@2012-06-28 | TSRO | 0.037% | 1.0% | 763 |
| FOSL@2004-01-02 | FOSL | 0.035% | 0.9% | 961 |
| SSP@2004-01-02 | SSP | 0.035% | 0.9% | 1383 |
| FOE@2004-01-02 | FOE | 0.035% | 0.9% | 1528 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00201 | 119.6% | 0.2399% | 0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00170 | 121.7% | 0.2074% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00137 | 124.5% | 0.1709% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00141 | 108.0% | 0.1521% | 0.4% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00233 | -64.1% | -0.1495% | -0.4% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00194 | 74.1% | 0.1441% | 0.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00192 | 74.6% | -0.1432% | -0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00060 | 230.9% | -0.1392% | -0.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00128 | 106.0% | 0.1358% | 0.4% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00147 | 91.1% | -0.1337% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.23 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **69,204**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
