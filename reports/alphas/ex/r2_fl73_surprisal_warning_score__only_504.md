# r2_fl73_surprisal_warning_score__only_504

FL73 single component 504: minus the sum over the firm's 8-K item 5.04 events (known by 15:30, member on the known day, within 5 sessions counted once) of 0.5^((t - t0)/126), kernel cut at 1,003 sessions; others 0, sessions with none NaN.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.11 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.24 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -588% / 27% / -138% |
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 1.18 |
| IC t-stat (Newey-West, 10 lags) | 3.62 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0026 / 0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 1.8% |
| cost-model cost a year | 0.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / 0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.09 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.17 | 0.06 |
| residual Sharpe after momentum and reversal | 0.11 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | -0.00 |
| rank IC x 100 | 0.61 | 0.08 |
| IC t-stat | 3.62 | 0.64 |
| P&L t-stat, gross, unsmoothed | 0.56 | 0.20 |
| Sharpe, gross, best-net half-life | 0.28 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.33 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.28 | **0.11** | 0.14 | 0.03 | 0.12 |
| unsmoothed (h0) | 0.17 | 0.02 | 0.16 | 0.01 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.06 | 0.24 | 0.05 | -0.01 | 0.08 | 0.29 | -0.08 | 0.34 | 0.01 | -0.31 | -0.31 | -0.29 | -0.38 | 0.29 | 0.33 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.17 | -0.19% | 0.27% | 2.2% |
| 2 | -0.06 | 0.20 | -0.12% | 0.25% | 2.0% |
| 5 | -0.04 | 0.22 | -0.08% | 0.24% | 1.9% |
| 10 | -0.03 | 0.22 | -0.06% | 0.23% | 1.9% |
| 20 | -0.01 | 0.24 | -0.03% | 0.23% | 1.8% |
| 40 | 0.00 | 0.26 | 0.01% | 0.23% | 1.8% |
| 60 | 0.02 | 0.28 | 0.03% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.61 | 0.60 | 0.60 | 0.60 | 0.61 | 0.62 | 0.63 | 0.63 | 0.63 | 0.64 | 0.63 | 0.63 | 0.64 | 0.64 | 0.64 | 0.64 | 0.64 | 0.64 | 0.65 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.06 | 0.22 | -0.13 | -0.07 | -0.49 | 0.22 | -0.13 |
| 2013 | 0.33 | -1.51 | -1.87 | -1.43 | -1.80 | -1.51 | -1.87 |
| 2014 | 1.39 | -0.12 | -0.47 | -0.16 | -0.52 | -0.12 | -0.47 |
| 2015 | 0.89 | 1.20 | 0.91 | 1.30 | 1.00 | 1.20 | 0.91 |
| 2016 | 0.09 | -0.96 | -1.24 | -1.36 | -1.65 | -0.96 | -1.24 |
| 2017 | 0.40 | 0.64 | 0.38 | 0.60 | 0.32 | 0.64 | 0.38 |
| 2018 | 0.28 | 0.73 | 0.43 | 0.49 | 0.17 | 0.73 | 0.43 |
| 2019 | 0.15 | 1.19 | 0.89 | 1.06 | 0.76 | 1.19 | 0.89 |
| 2020 | 0.12 | 0.48 | 0.29 | 0.43 | 0.23 | 0.48 | 0.29 |
| 2021 | 1.40 | 0.43 | 0.23 | 0.25 | 0.04 | 0.43 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.28

- Top 1% of name-days: -588% of the gross P&L (27% of the absolute contributions); top 10 names: -138%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.43% against 0.51%).
- Against the market: long side 0.31% a year (Sharpe 0.22), short side 0.20% (Sharpe 0.09; positive = its names lagged the market); long share 60%. Raw: long 8.18%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -32% | -0.16% | -0.19 | 0.22 |
| mid | 102% | 0.52% | 0.52 | 0.29 |
| high | 30% | 0.15% | 0.11 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GB@2004-01-02 | ITGR | -0.102% | -20.1% | 2517 |
| LOW@2004-01-02 | LOW | -0.093% | -18.3% | 2517 |
| RF@2004-01-02 | RF | -0.093% | -18.3% | 2496 |
| DHR@2004-01-02 | DHR | -0.091% | -17.9% | 2517 |
| ADI@2004-01-02 | ADI | -0.089% | -17.5% | 2517 |
| DPII@2004-01-02 | INFI | 0.088% | 17.3% | 962 |
| CYNO@2005-12-09 |  | -0.084% | -16.6% | 1111 |
| DOV@2004-01-02 | DOV | -0.081% | -15.9% | 2517 |
| AMGN@2004-01-02 | AMGN | -0.080% | -15.7% | 2517 |
| CMA@2004-01-02 | CMA | -0.079% | -15.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-14 | DPII@2004-01-02 | INFI | -0.00678 | -69.2% | 0.4686% | 9.2% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00546 | -50.5% | 0.2754% | 5.4% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.00495 | 55.5% | -0.2743% | -5.4% |  |
| 2015-07-23 | FTK@2005-07-27 | FTK | -0.00699 | 37.9% | -0.2649% | -5.2% |  |
| 2017-06-01 | GCI@2004-01-02 | TGNA | -0.00747 | -35.3% | 0.2638% | 5.2% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | -0.00685 | -38.1% | 0.2610% | 5.1% |  |
| 2018-05-04 | UEIC@2004-01-02 | UEIC | -0.00700 | -36.1% | 0.2530% | 5.0% |  |
| 2015-11-24 | WFR@2004-01-02 | SUNE | -0.00640 | 37.3% | -0.2390% | -4.7% |  |
| 2018-04-20 | CLW@2008-12-17 | CLW | -0.00699 | -33.6% | 0.2349% | 4.6% |  |
| 2016-01-07 | WFR@2004-01-02 | SUNE | -0.00589 | -39.4% | 0.2318% | 4.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: -922% of the gross P&L (27% of the absolute contributions); top 10 names: -163%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.25% against 0.33%).
- Against the market: long side 0.29% a year (Sharpe 0.21), short side 0.02% (Sharpe 0.01; positive = its names lagged the market); long share 94%. Raw: long 8.16%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -70% | -0.23% | -0.27 | 0.22 |
| mid | 139% | 0.46% | 0.44 | 0.29 |
| high | 32% | 0.10% | 0.08 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BKS@2004-01-02 | BKS | 0.099% | 30.1% | 1654 |
| CYNO@2005-12-09 |  | -0.096% | -29.1% | 1111 |
| CMA@2004-01-02 | CMA | -0.095% | -28.7% | 2517 |
| DHR@2004-01-02 | DHR | -0.092% | -27.9% | 2517 |
| EXPE@2005-08-09 | EXPE | -0.092% | -27.8% | 2517 |
| FL@2004-01-02 | FL | -0.092% | -27.7% | 2517 |
| ADI@2004-01-02 | ADI | -0.086% | -26.1% | 2517 |
| AMGN@2004-01-02 | AMGN | -0.085% | -25.6% | 2517 |
| DPII@2004-01-02 | INFI | 0.081% | 24.7% | 962 |
| GB@2004-01-02 | ITGR | -0.081% | -24.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-14 | DPII@2004-01-02 | INFI | -0.00638 | -69.2% | 0.4413% | 13.4% |  |
| 2014-09-03 | DPII@2004-01-02 | INFI | -0.00632 | 44.0% | -0.2784% | -8.4% |  |
| 2020-03-18 | SKYW@2004-01-02 | SKYW | -0.00607 | -44.8% | 0.2719% | 8.2% |  |
| 2015-02-06 | XLS@2011-11-01 | XLS | -0.00742 | 36.3% | -0.2691% | -8.2% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00533 | -50.5% | 0.2690% | 8.2% |  |
| 2017-06-01 | GCI@2004-01-02 | TGNA | -0.00754 | -35.3% | 0.2666% | 8.1% |  |
| 2016-12-08 | MW@2004-01-02 | TLRD | -0.00672 | 39.7% | -0.2664% | -8.1% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.00480 | 55.5% | -0.2663% | -8.1% |  |
| 2020-03-19 | SKYW@2004-01-02 | SKYW | -0.00608 | 43.7% | -0.2654% | -8.0% |  |
| 2015-07-23 | FTK@2005-07-27 | FTK | -0.00667 | 37.9% | -0.2528% | -7.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.44 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **63,086**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
