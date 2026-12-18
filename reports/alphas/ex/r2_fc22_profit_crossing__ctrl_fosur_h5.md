# r2_fc22_profit_crossing__ctrl_fosur_h5

Control on the __fcf_h5 book: FC10's standardised seasonal change of (cfo_q - capex_q) / assets[1] (the free-cash part alone) for the same names and sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.50** |
| Sharpe, gross, unsmoothed | 1.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.50 / 1.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.49 / 1.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 54% / 32% |
| rank IC (1 session ahead), mean | 0.0109 |
| IC information ratio, annualised | 1.90 |
| IC t-stat (Newey-West, 10 lags) | 1.57 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0635 / 5.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.09 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.81 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -2.51 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 6.0% |
| cost-model cost a year | 5.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 1.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 8% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.28.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.50 | 1.29 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.50 | 1.29 |
| residual Sharpe after momentum and reversal | 1.50 | 1.30 |
| Sharpe, gross, returns clipped at ±30% | 1.49 | 1.29 |
| rank IC x 100 | 1.09 | 0.45 |
| IC t-stat | 1.57 | 0.68 |
| P&L t-stat, gross, unsmoothed | 4.09 | 3.76 |
| Sharpe, gross, best-net half-life | 1.50 | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.81 | 0.76 |
| best-net half-life | 0 | 20 |
| style R² | 0.01 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.50 | **1.50** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.50 | 1.50 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.04 | 0.05 | -0.03 | -0.02 | 0.00 | 0.05 | 0.02 | 0.03 | 0.05 | -0.04 | -0.03 | -0.04 | -0.02 | 0.02 | 0.01 | 0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.81 | 1.50 | 0.87% | 0.76% | 6.0% |
| 2 | 0.60 | 1.10 | 0.80% | 0.63% | 5.0% |
| 5 | 0.66 | 1.02 | 1.24% | 0.62% | 4.9% |
| 10 | 0.61 | 0.93 | 1.42% | 0.66% | 5.2% |
| 20 | 0.76 | 1.06 | 2.20% | 0.72% | 5.7% |
| 40 | 0.15 | 0.38 | 0.45% | 0.43% | 3.4% |
| 60 | 0.15 | 0.38 | 0.45% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.09 | 0.21 | -0.45 | -0.30 | 0.32 | -0.21 | 0.09 | -0.59 | -0.63 | -0.21 | 0.10 | -0.54 | -0.14 | -0.88 | -0.73 | -0.71 | -0.09 | 0.25 | 0.83 | 0.69 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 5.95 | 1.74 | 1.15 | 1.74 | 1.15 | 1.74 | 1.15 |
| 2013 | 0.14 | 2.49 | 1.65 | 2.49 | 1.65 | 2.49 | 1.65 |
| 2014 | -0.02 | 0.71 | -0.19 | 0.71 | -0.19 | 0.71 | -0.19 |
| 2015 | -1.30 | 1.25 | 0.43 | 1.25 | 0.43 | 1.25 | 0.43 |
| 2016 | 0.71 | 1.77 | 0.90 | 1.77 | 0.90 | 1.77 | 0.90 |
| 2017 | 0.05 | 3.29 | 2.52 | 3.29 | 2.52 | 3.29 | 2.52 |
| 2018 | 2.37 | 1.45 | 0.63 | 1.45 | 0.63 | 1.45 | 0.63 |
| 2019 | 3.13 | 2.42 | 1.89 | 2.42 | 1.89 | 2.42 | 1.89 |
| 2020 | -1.12 | 0.67 | 0.25 | 0.67 | 0.25 | 0.67 | 0.25 |
| 2021 | -0.26 | 0.13 | -0.51 | 0.13 | -0.51 | 0.13 | -0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.50

- Top 1% of name-days: 85% of the gross P&L (54% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 1.49 (return a year 1.64% against 1.64%).
- Against the market: long side 0.56% a year (Sharpe 0.61), short side 1.09% (Sharpe 1.00; positive = its names lagged the market); long share 34%. Raw: long -0.51%, short 2.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 1.11% | 1.24 | 0.03 |
| mid | 34% | 0.55% | 0.75 | 0.03 |
| high | -1% | -0.02% | -0.04 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | 0.224% | 13.6% | 14 |
| ATI@2004-01-02 | ATI | -0.102% | -6.2% | 207 |
| MDR@2004-01-02 | MDR | -0.102% | -6.2% | 137 |
| PWR@2004-01-02 | PWR | 0.089% | 5.4% | 207 |
| ANR@2005-02-15 | ANR | 0.085% | 5.2% | 43 |
| REGI@2012-01-19 | REGI | 0.083% | 5.0% | 170 |
| SPWRA@2008-09-30 | SPWR | 0.079% | 4.8% | 196 |
| ANDE@2004-01-02 | ANDE | 0.066% | 4.0% | 207 |
| MDCA@2004-01-02 | MDCA | 0.056% | 3.4% | 66 |
| PGNX@2004-01-02 | PGNX | 0.055% | 3.3% | 63 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-11 | EDMC@2009-10-02 | EDMC | -0.17207 | -8.0% | 1.3838% | 8.4% |  |
| 2012-05-17 | EDMC@2009-10-02 | EDMC | -0.11542 | -7.2% | 0.8329% | 5.1% |  |
| 2012-05-10 | OKE@2004-01-02 | OKE | -0.38601 | 1.7% | -0.6656% | -4.1% |  |
| 2012-05-15 | MDR@2004-01-02 | MDR | 0.12465 | -3.2% | -0.4025% | -2.5% |  |
| 2015-03-02 | PCRX@2011-02-03 | PCRX | 0.02024 | -19.6% | -0.3963% | -2.4% |  |
| 2012-05-17 | PWR@2004-01-02 | PWR | -0.10487 | -3.2% | 0.3367% | 2.1% |  |
| 2020-05-11 | DRNA@2014-01-30 | DRNA | 0.01909 | 16.8% | 0.3215% | 2.0% |  |
| 2016-08-05 | BMY@2004-01-02 | BMY | 0.01925 | -16.0% | -0.3077% | -1.9% |  |
| 2012-05-17 | MDR@2004-01-02 | MDR | 0.12501 | -2.4% | -0.3018% | -1.8% |  |
| 2021-05-13 | FLR@2004-01-02 | FLR | -0.01460 | -20.4% | 0.2978% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.54 | 1.49 | 1.05 |

## Trials

Trials in this window, every evaluation counted: **69,190**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
