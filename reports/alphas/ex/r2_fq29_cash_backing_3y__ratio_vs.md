# r2_fq29_cash_backing_3y__ratio_vs

__ratio sized by inverse volatility.

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.69 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 11% / 41% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.20 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 2.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.38 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / 0.59% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 62% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.81 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | 0.81 |
| residual Sharpe after momentum and reversal | 0.69 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.81 |
| rank IC x 100 | 0.16 | 0.19 |
| IC t-stat | 2.20 | 2.53 |
| P&L t-stat, gross, unsmoothed | 2.38 | 2.68 |
| Sharpe, gross, best-net half-life | 0.71 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.33 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.71 | **0.69** | 0.02 | -0.00 | 0.01 |
| unsmoothed (h0) | 0.71 | 0.69 | 0.02 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.00 | -0.01 | -0.05 | 0.06 | -0.01 | 0.03 | -0.02 | -0.05 | 0.02 | -0.05 | -0.11 | -0.05 | -0.03 | -0.01 | 0.03 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.71 | 0.18% | 0.36% | 2.9% |
| 2 | 0.14 | 0.66 | 0.15% | 0.33% | 2.6% |
| 5 | 0.12 | 0.63 | 0.13% | 0.32% | 2.6% |
| 10 | 0.11 | 0.61 | 0.12% | 0.32% | 2.5% |
| 20 | 0.09 | 0.60 | 0.10% | 0.31% | 2.5% |
| 40 | 0.11 | 0.62 | 0.12% | 0.31% | 2.4% |
| 60 | 0.11 | 0.62 | 0.12% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.15 | 0.14 | 0.13 | 0.13 | 0.13 | 0.13 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.13 | 0.12 | 0.12 | 0.13 | 0.13 | 0.12 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 1.30 | 0.72 | 1.30 | 0.72 | 1.30 | 0.72 |
| 2013 | 0.22 | 1.53 | 0.86 | 1.53 | 0.86 | 1.53 | 0.86 |
| 2014 | 0.64 | 1.78 | 1.21 | 1.78 | 1.21 | 1.78 | 1.21 |
| 2015 | 0.32 | 1.74 | 1.12 | 1.74 | 1.12 | 1.74 | 1.12 |
| 2016 | 0.33 | 0.67 | 0.14 | 0.67 | 0.14 | 0.67 | 0.14 |
| 2017 | 0.18 | 0.64 | -0.00 | 0.64 | -0.00 | 0.64 | -0.00 |
| 2018 | 0.17 | 1.09 | 0.58 | 1.09 | 0.58 | 1.09 | 0.58 |
| 2019 | -0.09 | 0.10 | -0.44 | 0.10 | -0.44 | 0.10 | -0.44 |
| 2020 | -0.55 | -1.46 | -1.95 | -1.46 | -1.95 | -1.46 | -1.95 |
| 2021 | 0.07 | 0.86 | 0.39 | 0.86 | 0.39 | 0.86 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.71

- Top 1% of name-days: 36% of the gross P&L (11% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 0.78% against 0.79%).
- Against the market: long side 0.20% a year (Sharpe 0.12), short side 0.59% (Sharpe 0.34; positive = its names lagged the market); long share 25%. Raw: long 8.07%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.16% | 0.24 | 0.30 |
| mid | 46% | 0.36% | 0.55 | 0.32 |
| high | 34% | 0.27% | 0.43 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FPL@2004-01-02 | NEE | 0.068% | 8.7% | 2517 |
| CWT@2004-01-02 | CWT | 0.061% | 7.7% | 2517 |
| FTNT@2009-11-18 | FTNT | 0.052% | 6.5% | 2429 |
| CD@2004-01-02 | CAR | 0.049% | 6.2% | 2400 |
| DTE@2004-01-02 | DTE | 0.048% | 6.0% | 2517 |
| AEP@2004-01-02 | AEP | 0.046% | 5.9% | 2517 |
| AAWW@2006-05-31 | AAWW | 0.046% | 5.9% | 2431 |
| NFLX@2004-01-02 | NFLX | -0.046% | -5.8% | 2517 |
| MRTN@2004-01-02 | MRTN | 0.044% | 5.6% | 2429 |
| RUN@2015-08-05 | RUN | -0.042% | -5.4% | 999 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00203 | 62.9% | -0.1276% | -1.6% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00114 | 108.3% | 0.1232% | 1.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00104 | 114.4% | 0.1190% | 1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00073 | 146.0% | -0.1060% | -1.3% |  |
| 2020-03-17 | CWT@2004-01-02 | CWT | 0.00354 | 29.4% | 0.1038% | 1.3% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00149 | -64.1% | 0.0958% | 1.2% |  |
| 2020-03-17 | SJW@2004-01-02 | SJW | 0.00353 | 26.3% | 0.0928% | 1.2% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | 0.00179 | 51.2% | 0.0917% | 1.2% |  |
| 2020-10-08 | EV@2004-01-02 | EV | -0.00189 | 48.1% | -0.0909% | -1.2% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00233 | -38.6% | 0.0900% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.16 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **37,774**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
