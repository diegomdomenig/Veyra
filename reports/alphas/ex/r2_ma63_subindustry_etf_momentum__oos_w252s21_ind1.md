# r2_ma63_subindustry_etf_momentum__oos_w252s21_ind1

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: as __oos_w252s21, one ETF per industry code.

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.32 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.45 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -26% / 12% / -11% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.64 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / -0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.17 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.25 | 0.10 |
| residual Sharpe after momentum and reversal | 0.32 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.21 |
| rank IC x 100 | 0.05 | 0.15 |
| IC t-stat | 0.64 | 1.27 |
| P&L t-stat, gross, unsmoothed | 0.80 | 0.33 |
| Sharpe, gross, best-net half-life | 0.41 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.32** | 0.13 | -0.02 | 0.18 |
| unsmoothed (h0) | 0.25 | 0.15 | 0.13 | -0.02 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | 0.02 | -0.03 | 0.06 | -0.03 | 0.38 | 0.07 | 0.14 | 0.06 | -0.18 | -0.21 | -0.13 | -0.14 | 0.13 | 0.18 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.97 | 0.25 | -1.36% | 1.46% | 11.6% |
| 2 | -0.43 | 0.25 | -0.59% | 0.70% | 5.5% |
| 5 | -0.28 | 0.26 | -0.39% | 0.50% | 4.0% |
| 10 | -0.21 | 0.26 | -0.29% | 0.40% | 3.2% |
| 20 | -0.14 | 0.28 | -0.20% | 0.33% | 2.6% |
| 40 | -0.05 | 0.34 | -0.07% | 0.28% | 2.3% |
| 60 | 0.03 | 0.41 | 0.04% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.04 | 0.03 | 0.04 | 0.04 | 0.04 | 0.06 | 0.09 | 0.10 | 0.10 | 0.10 | 0.08 | 0.07 | 0.06 | 0.07 | 0.06 | 0.04 | 0.05 | 0.06 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 0.10 | -0.33 | -0.20 | -1.67 | 0.10 | -0.33 |
| 2013 | -0.14 | 0.50 | -0.02 | -0.19 | -1.82 | 0.50 | -0.02 |
| 2014 | -0.03 | 0.65 | 0.22 | -0.20 | -1.78 | 0.65 | 0.22 |
| 2015 | 0.40 | 1.41 | 1.12 | 1.33 | 0.34 | 1.41 | 1.12 |
| 2016 | -0.05 | -0.66 | -1.00 | -0.70 | -2.04 | -0.66 | -1.00 |
| 2017 | 0.37 | 1.06 | 0.58 | 1.92 | 0.09 | 1.06 | 0.58 |
| 2018 | -0.01 | 0.35 | -0.07 | -0.25 | -1.42 | 0.35 | -0.07 |
| 2019 | -0.07 | 0.46 | 0.05 | -0.24 | -1.53 | 0.46 | 0.05 |
| 2020 | 0.13 | -0.12 | -0.49 | 0.15 | -0.67 | -0.12 | -0.49 |
| 2021 | 0.06 | 0.59 | 0.28 | 0.65 | -0.37 | 0.59 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: -26% of the gross P&L (12% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.61% against 0.56%).
- Against the market: long side 0.60% a year (Sharpe 0.46), short side -0.05% (Sharpe -0.03; positive = its names lagged the market); long share 108%. Raw: long 8.47%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 104% | 0.58% | 0.66 | 0.28 |
| mid | -1% | -0.00% | -0.00 | 0.32 |
| high | -4% | -0.02% | -0.03 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MSTR@2004-01-02 | MSTR | 0.035% | 6.4% | 2517 |
| TRGP@2010-12-07 | TRGP | -0.033% | -5.9% | 1992 |
| MANH@2004-01-02 | MANH | -0.032% | -5.7% | 2517 |
| BCEI@2011-12-15 |  | -0.030% | -5.5% | 1044 |
| DECK@2004-01-02 | DECK | -0.029% | -5.2% | 2517 |
| FITB@2004-01-02 | FITB | 0.029% | 5.2% | 2517 |
| WDC@2004-01-02 | WDC | 0.028% | 5.1% | 2517 |
| FOSL@2004-01-02 | FOSL | -0.028% | -5.0% | 2053 |
| TUP@2004-01-02 | TUP | -0.026% | -4.7% | 2368 |
| BYD@2004-01-02 | BYD | 0.025% | 4.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00066 | 230.9% | -0.1535% | -2.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00160 | 87.7% | -0.1406% | -2.5% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00155 | 78.7% | -0.1223% | -2.2% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00126 | 86.9% | 0.1093% | 2.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00113 | 92.6% | -0.1045% | -1.9% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00116 | 80.4% | -0.0935% | -1.7% |  |
| 2020-03-19 | ESGR@2004-01-02 | ESGR | -0.00268 | 31.7% | -0.0851% | -1.5% |  |
| 2020-03-18 | ESGR@2004-01-02 | ESGR | -0.00268 | -31.6% | 0.0847% | 1.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00067 | 124.5% | 0.0838% | 1.5% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | -0.00132 | 62.4% | -0.0824% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: 46% of the gross P&L (12% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.39% against 0.35%).
- Against the market: long side 0.56% a year (Sharpe 0.41), short side -0.22% (Sharpe -0.15; positive = its names lagged the market); long share 165%. Raw: long 8.43%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.13% | 0.15 | 0.28 |
| mid | 26% | 0.09% | 0.12 | 0.32 |
| high | 37% | 0.13% | 0.15 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MSTR@2004-01-02 | MSTR | 0.036% | 10.5% | 2517 |
| PBF@2012-12-13 | PBF | 0.034% | 9.9% | 1427 |
| HBHC@2004-01-02 | HWC | -0.032% | -9.2% | 2517 |
| OTEX@2004-01-02 | OTEX | -0.031% | -8.9% | 2517 |
| STT@2004-01-02 | STT | 0.030% | 8.6% | 2517 |
| OZRK@2004-01-02 | OZK | 0.029% | 8.5% | 2517 |
| HXL@2004-01-02 | HXL | -0.029% | -8.4% | 2517 |
| BYD@2004-01-02 | BYD | 0.029% | 8.3% | 2517 |
| TRGP@2010-12-07 | TRGP | -0.028% | -8.1% | 1992 |
| SPN@2004-01-02 | SPN | 0.028% | 7.9% | 1761 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00142 | 78.7% | -0.1121% | -3.2% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.00209 | 47.9% | 0.1004% | 2.9% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00122 | 80.4% | -0.0984% | -2.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00105 | 92.6% | -0.0976% | -2.8% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | -0.00191 | 50.4% | -0.0964% | -2.8% |  |
| 2020-03-19 | PRFT@2004-01-02 | PRFT | -0.00249 | 37.9% | -0.0944% | -2.7% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00126 | 74.6% | 0.0941% | 2.7% |  |
| 2012-07-23 | NXY@2004-01-02 | NXY | 0.00177 | 51.8% | 0.0919% | 2.6% |  |
| 2018-02-08 | IRBT@2005-11-09 | IRBT | 0.00286 | -32.1% | -0.0917% | -2.6% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | -0.00143 | 62.4% | -0.0893% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.04 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **85,990**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
