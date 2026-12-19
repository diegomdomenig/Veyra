# r2_ma63_subindustry_etf_momentum__oos_ind1

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: as __oos, one ETF per industry code (the most liquid at the refit).

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.32 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 12% / -15% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.45 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.01 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / -0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.26 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.34 | 0.26 |
| residual Sharpe after momentum and reversal | 0.37 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.26 |
| rank IC x 100 | 0.12 | 0.23 |
| IC t-stat | 1.45 | 1.69 |
| P&L t-stat, gross, unsmoothed | 1.07 | 0.83 |
| Sharpe, gross, best-net half-life | 0.13 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.34 | **0.37** | 0.10 | -0.06 | 0.11 |
| unsmoothed (h0) | 0.34 | 0.37 | 0.10 | -0.06 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | -0.02 | -0.00 | 0.00 | -0.08 | 0.43 | 0.14 | 0.06 | 0.12 | -0.15 | -0.18 | -0.13 | -0.09 | 0.08 | 0.24 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | 0.34 | -1.60% | 1.89% | 15.0% |
| 2 | -0.42 | 0.29 | -0.66% | 0.85% | 6.8% |
| 5 | -0.35 | 0.19 | -0.55% | 0.60% | 4.7% |
| 10 | -0.35 | 0.11 | -0.54% | 0.47% | 3.7% |
| 20 | -0.36 | 0.05 | -0.55% | 0.38% | 3.0% |
| 40 | -0.31 | 0.07 | -0.47% | 0.32% | 2.6% |
| 60 | -0.23 | 0.13 | -0.36% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.11 | 0.13 | 0.12 | 0.07 | 0.07 | 0.06 | 0.08 | 0.07 | 0.07 | 0.08 | 0.07 | 0.07 | 0.06 | 0.03 | 0.04 | 0.02 | 0.01 | 0.00 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | -1.31 | -3.10 | -1.31 | -3.10 | -0.20 | -0.61 |
| 2013 | -0.27 | -0.55 | -2.25 | -0.55 | -2.25 | -0.20 | -0.69 |
| 2014 | 0.15 | 0.22 | -2.16 | 0.22 | -2.16 | -0.53 | -1.04 |
| 2015 | 0.83 | 2.78 | 1.51 | 2.78 | 1.51 | 2.20 | 1.90 |
| 2016 | 0.04 | -0.08 | -1.66 | -0.08 | -1.66 | -1.40 | -1.78 |
| 2017 | 0.06 | 0.55 | -1.14 | 0.55 | -1.14 | 0.78 | 0.30 |
| 2018 | 0.04 | -0.04 | -1.63 | -0.04 | -1.63 | 0.29 | -0.12 |
| 2019 | 0.09 | -0.76 | -2.41 | -0.76 | -2.41 | -0.56 | -1.01 |
| 2020 | 0.27 | 0.78 | -0.02 | 0.78 | -0.02 | 0.44 | 0.16 |
| 2021 | 0.14 | 0.46 | -0.53 | 0.46 | -0.53 | -0.30 | -0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.34

- Top 1% of name-days: 29% of the gross P&L (12% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.49% against 0.54%).
- Against the market: long side 0.52% a year (Sharpe 0.37), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 8.40%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.21% | 0.25 | 0.29 |
| mid | 20% | 0.11% | 0.13 | 0.32 |
| high | 41% | 0.22% | 0.23 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HAL@2004-01-02 | HAL | -0.043% | -7.9% | 2517 |
| PTEN@2004-01-02 | PTEN | -0.035% | -6.4% | 2096 |
| JAZZ@2007-06-01 | JAZZ | -0.034% | -6.3% | 2412 |
| JOYG@2004-01-02 |  | 0.033% | 6.0% | 1340 |
| MHO@2004-01-02 | MHO | -0.031% | -5.7% | 2517 |
| BPFH@2004-01-02 |  | -0.029% | -5.4% | 2411 |
| ORA@2004-11-11 | ORA | 0.028% | 5.2% | 2517 |
| X@2004-01-02 | X | 0.027% | 5.1% | 2517 |
| ENDP@2004-01-02 | ENDP | 0.026% | 4.8% | 1948 |
| JBX@2004-01-02 | JACK | -0.025% | -4.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.00279 | 47.9% | 0.1339% | 2.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00065 | 172.2% | 0.1120% | 2.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00091 | 121.7% | 0.1104% | 2.0% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00244 | -44.4% | 0.1083% | 2.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00104 | 97.6% | -0.1017% | -1.9% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00191 | -52.9% | 0.1012% | 1.9% |  |
| 2020-03-09 | PTEN@2004-01-02 | PTEN | 0.00219 | -44.7% | -0.0979% | -1.8% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.00138 | 69.1% | 0.0952% | 1.8% |  |
| 2020-03-24 | AL@2011-04-19 | AL | -0.00199 | 45.4% | -0.0905% | -1.7% |  |
| 2020-03-09 | HAL@2004-01-02 | HAL | 0.00232 | -37.6% | -0.0872% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.20 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **85,416**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
