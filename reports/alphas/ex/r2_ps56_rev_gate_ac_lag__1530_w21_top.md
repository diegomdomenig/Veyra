# r2_ps56_rev_gate_ac_lag__1530_w21_top

__1530_w21 within the more liquid half.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.80 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 0% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.18 |
| IC t-stat (Newey-West, 10 lags) | 3.34 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 4.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.93 |
| Sharpe, net of 5 bps/side, best-gross half-life | -11.01 |
| Sharpe, net, traded one session later | -1.02 |
| Sharpe, net of the cost model ($100M) | -1.64 |
| annual return, net of 5 bps | -1.50% |
| daily turnover | 16.6% |
| cost-model cost a year | 3.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / 0.57% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.62 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.72 | 0.43 |
| residual Sharpe after momentum and reversal | 0.80 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.72 |
| rank IC x 100 | 0.17 | 0.17 |
| IC t-stat | 3.34 | 3.05 |
| P&L t-stat, gross, unsmoothed | 2.21 | 1.32 |
| Sharpe, gross, best-net half-life | 0.53 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.93 | -0.73 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.80** | -0.02 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.72 | 0.80 | -0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.06 | 0.03 | 0.02 | -0.02 | 0.06 | -0.21 | -0.07 | -0.08 | -0.14 | 0.06 | 0.10 | 0.01 | 0.05 | -0.02 | 0.08 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.01 | 0.72 | -15.48% | 16.25% | 129.0% |
| 2 | -6.14 | 0.66 | -9.37% | 10.13% | 80.4% |
| 5 | -4.09 | 0.61 | -6.21% | 6.88% | 54.6% |
| 10 | -2.84 | 0.64 | -4.25% | 4.96% | 39.4% |
| 20 | -1.88 | 0.64 | -2.83% | 3.54% | 28.1% |
| 40 | -1.18 | 0.61 | -1.83% | 2.53% | 20.1% |
| 60 | -0.93 | 0.53 | -1.50% | 2.10% | 16.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.05 | -0.03 | -0.02 | 0.03 | 0.03 | -0.02 | 0.02 | -0.06 | -0.00 | 0.03 | 0.02 | 0.02 | -0.00 | 0.03 | 0.00 | -0.04 | 0.04 | -0.00 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -0.12 | -13.73 | -0.12 | -13.73 | 1.46 | -0.02 |
| 2013 | 0.32 | 1.61 | -13.62 | 1.61 | -13.62 | 0.95 | -1.19 |
| 2014 | 0.45 | 2.33 | -11.39 | 2.33 | -11.39 | -0.70 | -2.38 |
| 2015 | 0.43 | 2.64 | -10.39 | 2.64 | -10.39 | 0.22 | -1.22 |
| 2016 | 0.09 | -0.40 | -12.06 | -0.40 | -12.06 | 2.00 | 0.28 |
| 2017 | 0.13 | -0.19 | -15.46 | -0.19 | -15.46 | -0.69 | -2.49 |
| 2018 | 0.10 | 1.03 | -12.54 | 1.03 | -12.54 | 2.02 | 0.11 |
| 2019 | 0.22 | 0.92 | -13.29 | 0.92 | -13.29 | 0.49 | -1.19 |
| 2020 | 0.12 | 0.45 | -7.34 | 0.45 | -7.34 | 1.02 | -0.12 |
| 2021 | -0.11 | -0.06 | -8.76 | -0.06 | -8.76 | -0.58 | -1.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: 0% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.06% against 1.01%).
- Against the market: long side 0.11% a year (Sharpe 0.06), short side 0.90% (Sharpe 0.49; positive = its names lagged the market); long share 11%. Raw: long 8.00%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 37% | 0.38% | 0.42 | 0.33 |
| high | 63% | 0.64% | 0.56 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | -0.052% | -5.2% | 2006 |
| HLF@2004-12-16 | HLF | 0.048% | 4.8% | 2483 |
| BIIB@2004-01-02 | BIIB | 0.044% | 4.4% | 2516 |
| ALNY@2004-05-28 | ALNY | -0.042% | -4.1% | 2129 |
| MRO@2004-01-02 | MRO | -0.041% | -4.1% | 2452 |
| IIVI@2004-01-02 | IIVI | 0.040% | 4.0% | 812 |
| RS@2004-01-02 | RS | 0.040% | 3.9% | 2499 |
| WXS@2005-02-16 | WEX | 0.040% | 3.9% | 1884 |
| SLW@2005-07-06 | WPM | -0.040% | -3.9% | 2479 |
| XEC@2004-01-02 |  | 0.039% | 3.9% | 2454 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00245 | 134.8% | 0.3309% | 3.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00233 | 108.0% | -0.2517% | -2.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00260 | 67.9% | -0.1768% | -1.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00182 | 95.2% | 0.1735% | 1.7% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.00314 | 52.7% | -0.1654% | -1.6% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00212 | 73.9% | 0.1563% | 1.5% |  |
| 2021-01-28 | GME@2004-01-02 | GME | 0.00329 | -44.3% | -0.1457% | -1.4% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00226 | -64.1% | -0.1450% | -1.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00072 | 199.7% | -0.1430% | -1.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00123 | 112.2% | 0.1385% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.16 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **67,643**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
