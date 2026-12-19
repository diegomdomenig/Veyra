# r2_ma63_subindustry_etf_momentum__oos_w252s21_ridge1

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: as __oos_w252s21, ridge penalty 1.0 x the mean diagonal.

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.29 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.41 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 105% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.56 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.76 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / -0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.22 |
| residual Sharpe after momentum and reversal | 0.29 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.25 |
| rank IC x 100 | 0.04 | 0.15 |
| IC t-stat | 0.56 | 1.20 |
| P&L t-stat, gross, unsmoothed | 1.27 | 0.72 |
| Sharpe, gross, best-net half-life | 0.27 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.29** | 0.13 | -0.01 | 0.16 |
| unsmoothed (h0) | 0.40 | 0.29 | 0.13 | -0.01 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | 0.02 | -0.02 | 0.06 | -0.04 | 0.37 | 0.06 | 0.08 | 0.06 | -0.15 | -0.17 | -0.09 | -0.11 | 0.12 | 0.17 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | 0.40 | -1.12% | 1.45% | 11.5% |
| 2 | -0.27 | 0.37 | -0.40% | 0.70% | 5.6% |
| 5 | -0.20 | 0.31 | -0.30% | 0.51% | 4.0% |
| 10 | -0.20 | 0.24 | -0.30% | 0.40% | 3.2% |
| 20 | -0.20 | 0.20 | -0.29% | 0.33% | 2.6% |
| 40 | -0.16 | 0.22 | -0.23% | 0.29% | 2.3% |
| 60 | -0.10 | 0.27 | -0.14% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.04 | 0.04 | 0.04 | 0.07 | 0.06 | 0.06 | 0.08 | 0.08 | 0.07 | 0.07 | 0.05 | 0.04 | 0.04 | 0.06 | 0.07 | 0.05 | 0.05 | 0.05 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -0.27 | -1.49 | -0.27 | -1.49 | 0.04 | -0.36 |
| 2013 | -0.12 | 0.22 | -1.34 | 0.22 | -1.34 | 1.56 | 1.08 |
| 2014 | -0.02 | 0.14 | -1.49 | 0.14 | -1.49 | 0.45 | 0.01 |
| 2015 | 0.50 | 2.06 | 0.97 | 2.06 | 0.97 | 1.48 | 1.14 |
| 2016 | -0.10 | -0.33 | -1.32 | -0.33 | -1.32 | -0.49 | -0.85 |
| 2017 | 0.28 | 1.21 | -0.89 | 1.21 | -0.89 | -0.46 | -0.96 |
| 2018 | -0.03 | -0.18 | -1.41 | -0.18 | -1.41 | 0.49 | 0.08 |
| 2019 | -0.09 | -0.00 | -1.28 | -0.00 | -1.28 | 0.17 | -0.25 |
| 2020 | 0.16 | 0.58 | -0.18 | 0.58 | -0.18 | 0.05 | -0.29 |
| 2021 | -0.06 | 0.46 | -0.48 | 0.46 | -0.48 | -0.05 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: 105% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.59% against 0.59%).
- Against the market: long side 0.72% a year (Sharpe 0.55), short side -0.14% (Sharpe -0.10; positive = its names lagged the market); long share 125%. Raw: long 8.59%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.35% | 0.38 | 0.28 |
| mid | -0% | -0.00% | -0.00 | 0.32 |
| high | 41% | 0.24% | 0.28 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BYD@2004-01-02 | BYD | 0.036% | 6.2% | 2517 |
| MSTR@2004-01-02 | MSTR | 0.034% | 5.8% | 2517 |
| MANH@2004-01-02 | MANH | -0.033% | -5.7% | 2517 |
| NAV@2004-01-02 |  | 0.031% | 5.3% | 2411 |
| XHR@2015-02-04 | XHR | -0.028% | -4.8% | 942 |
| AAPL@2004-01-02 | AAPL | -0.028% | -4.8% | 2517 |
| IMO@2004-01-02 | IMO | 0.028% | 4.8% | 2517 |
| DXPE@2004-01-02 | DXPE | 0.028% | 4.7% | 2161 |
| HBHC@2004-01-02 | HWC | -0.027% | -4.6% | 2517 |
| MPCw@2011-06-23 | MPC | -0.027% | -4.6% | 1845 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00054 | 230.9% | 0.1238% | 2.1% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00155 | 78.7% | -0.1216% | -2.1% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.00232 | 47.9% | 0.1113% | 1.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00085 | 124.5% | 0.1058% | 1.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00071 | 130.4% | -0.0927% | -1.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00077 | 119.6% | 0.0916% | 1.6% |  |
| 2012-07-23 | NXY@2004-01-02 | NXY | 0.00174 | 51.8% | 0.0902% | 1.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00097 | 92.6% | -0.0895% | -1.5% |  |
| 2020-11-09 | XHR@2015-02-04 | XHR | -0.00247 | 35.2% | -0.0868% | -1.5% |  |
| 2020-03-19 | PRFT@2004-01-02 | PRFT | -0.00228 | 37.9% | -0.0866% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.02 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **86,116**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
