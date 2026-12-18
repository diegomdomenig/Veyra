# r2_ma16_foreign_overnight_gap

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: joint exposures to EFA, EEM, EWJ, EWG, FXI and EWZ times their overnight shocks, orthogonal to the stock's overnight residual e_on (the catalogue's main).

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.48 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.41 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 11% / 20% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.28 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.20 |
| Sharpe, net, traded one session later | -1.07 |
| Sharpe, net of the cost model ($100M) | -2.57 |
| annual return, net of 5 bps | -1.80% |
| daily turnover | 14.0% |
| cost-model cost a year | 4.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / -0.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.44 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.44 |
| residual Sharpe after momentum and reversal | 0.48 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.43 |
| rank IC x 100 | 0.11 | 0.13 |
| IC t-stat | 1.28 | 1.16 |
| P&L t-stat, gross, unsmoothed | 1.30 | 1.45 |
| Sharpe, gross, best-net half-life | 0.12 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.04 | -0.55 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.41 | **0.48** | 0.00 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.40 | 0.41 | -0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.15 | 0.10 | 0.04 | -0.02 | 0.02 | 0.19 | 0.14 | 0.12 | 0.03 | -0.12 | -0.18 | -0.22 | -0.17 | 0.10 | 0.11 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.13 | 0.40 | -15.53% | 15.88% | 126.0% |
| 2 | -6.20 | 0.41 | -9.62% | 10.00% | 79.3% |
| 5 | -4.15 | 0.32 | -6.42% | 6.67% | 53.0% |
| 10 | -3.04 | 0.14 | -4.70% | 4.66% | 37.0% |
| 20 | -2.07 | 0.10 | -3.29% | 3.19% | 25.3% |
| 40 | -1.32 | 0.12 | -2.23% | 2.18% | 17.3% |
| 60 | -1.04 | 0.12 | -1.80% | 1.76% | 14.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.21 | -0.00 | 0.02 | -0.07 | 0.05 | 0.03 | 0.09 | -0.01 | 0.11 | 0.06 | -0.03 | 0.02 | -0.15 | -0.01 | 0.08 | 0.06 | -0.07 | 0.05 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.04 | -8.75 | 0.14 | -14.21 | -0.28 | -1.96 |
| 2013 | 0.09 | 0.13 | -10.21 | 0.91 | -17.22 | 0.28 | -1.97 |
| 2014 | -0.16 | -0.09 | -9.37 | -0.56 | -16.49 | -0.46 | -2.39 |
| 2015 | -0.19 | -1.05 | -8.25 | -0.87 | -11.77 | -0.05 | -1.42 |
| 2016 | 0.08 | -0.52 | -6.71 | 0.28 | -8.80 | -1.69 | -3.44 |
| 2017 | 0.12 | 0.55 | -7.87 | 0.17 | -12.56 | -1.64 | -3.14 |
| 2018 | 0.41 | 0.97 | -6.56 | 1.59 | -11.48 | 1.18 | -0.04 |
| 2019 | 0.83 | 1.32 | -5.09 | 1.90 | -8.51 | -1.09 | -2.26 |
| 2020 | 0.20 | 1.25 | -3.09 | 1.07 | -5.67 | 1.89 | 1.32 |
| 2021 | -0.32 | 0.78 | -4.17 | -0.68 | -8.68 | 0.60 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.41

- Top 1% of name-days: 49% of the gross P&L (11% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.62% against 0.63%).
- Against the market: long side 0.78% a year (Sharpe 0.67), short side -0.15% (Sharpe -0.13; positive = its names lagged the market); long share 124%. Raw: long 8.66%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.06% | 0.07 | 0.30 |
| mid | 42% | 0.27% | 0.32 | 0.32 |
| high | 49% | 0.31% | 0.36 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLNE@2007-05-25 | CLNE | 0.031% | 4.9% | 1136 |
| AL@2011-04-19 | AL | 0.030% | 4.7% | 2139 |
| SGMS@2004-01-02 | SGMS | 0.030% | 4.7% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.029% | 4.6% | 1595 |
| IIVI@2004-01-02 | IIVI | 0.029% | 4.6% | 2517 |
| CVI@2007-10-23 | CVI | 0.028% | 4.5% | 2517 |
| FANG@2012-10-12 | FANG | -0.027% | -4.3% | 1761 |
| WLL@2004-01-02 | WLL | -0.025% | -4.0% | 2077 |
| EXPE@2005-08-09 | EXPE | -0.025% | -4.0% | 2202 |
| ATI@2004-01-02 | ATI | 0.025% | 3.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00099 | 120.1% | -0.1188% | -1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00049 | 230.9% | 0.1126% | 1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00062 | 171.6% | 0.1066% | 1.7% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00152 | 69.6% | -0.1058% | -1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00074 | 134.8% | -0.1002% | -1.6% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00146 | -64.1% | 0.0939% | 1.5% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00153 | -61.3% | 0.0934% | 1.5% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00101 | 89.7% | 0.0907% | 1.4% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00167 | -52.9% | 0.0885% | 1.4% |  |
| 2020-03-13 | SM@2004-01-02 | SM | -0.00249 | 35.5% | -0.0885% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 45% of the gross P&L (11% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.57% against 0.60%).
- Against the market: long side 0.81% a year (Sharpe 0.70), short side -0.20% (Sharpe -0.17; positive = its names lagged the market); long share 134%. Raw: long 8.69%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -26% | -0.15% | -0.19 | 0.30 |
| mid | 86% | 0.52% | 0.63 | 0.32 |
| high | 40% | 0.24% | 0.28 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLNE@2007-05-25 | CLNE | 0.031% | 5.2% | 1136 |
| BKE@2004-01-02 | BKE | 0.030% | 4.9% | 2517 |
| PVAC@2016-12-28 | PVAC | -0.028% | -4.7% | 122 |
| AIR@2004-01-02 | AIR | -0.028% | -4.6% | 2517 |
| IIVI@2004-01-02 | IIVI | 0.027% | 4.6% | 2517 |
| WD@2010-12-15 | WD | 0.026% | 4.4% | 1299 |
| LAZ@2005-05-05 | LAZ | 0.026% | 4.3% | 2517 |
| NAV@2004-01-02 |  | 0.026% | 4.3% | 2391 |
| LE@2014-04-07 | LE | -0.025% | -4.2% | 1383 |
| PVH@2004-01-02 | PVH | 0.025% | 4.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00121 | 171.6% | 0.2080% | 3.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00094 | 146.0% | -0.1367% | -2.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00137 | 92.7% | -0.1270% | -2.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00103 | 121.7% | -0.1251% | -2.1% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00141 | -64.1% | 0.0902% | 1.5% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00137 | 65.0% | -0.0892% | -1.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00074 | 120.1% | -0.0891% | -1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00067 | 130.4% | -0.0871% | -1.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00070 | 119.6% | 0.0834% | 1.4% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00110 | -73.9% | 0.0812% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.16 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **32,902**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
