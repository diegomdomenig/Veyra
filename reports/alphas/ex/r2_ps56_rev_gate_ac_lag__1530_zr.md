# r2_ps56_rev_gate_ac_lag__1530_zr

__1530 with rho_1 on clip(x/sigma, +-3).

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.41** |
| Sharpe, gross, unsmoothed | 1.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.56 / 1.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.35 / 1.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 11% / 15% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 2.24 |
| IC t-stat (Newey-West, 10 lags) | 6.44 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 6.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.98 |
| Sharpe, net of 5 bps/side, best-gross half-life | -12.18 |
| Sharpe, net, traded one session later | -1.27 |
| Sharpe, net of the cost model ($100M) | -3.66 |
| annual return, net of 5 bps | -1.60% |
| daily turnover | 18.1% |
| cost-model cost a year | 6.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.41 | 1.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.41 | 1.32 |
| residual Sharpe after momentum and reversal | 1.56 | 1.44 |
| Sharpe, gross, returns clipped at ±30% | 1.35 | 1.28 |
| rank IC x 100 | 0.33 | 0.36 |
| IC t-stat | 6.44 | 6.39 |
| P&L t-stat, gross, unsmoothed | 4.52 | 4.60 |
| Sharpe, gross, best-net half-life | 0.57 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.98 | -0.99 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.41 | **1.56** | 0.00 | -0.05 | 0.03 |
| unsmoothed (h0) | 1.41 | 1.56 | 0.00 | -0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.11 | 0.02 | 0.03 | -0.01 | -0.04 | 0.06 | 0.13 | 0.02 | 0.05 | -0.08 | -0.07 | -0.06 | -0.09 | 0.07 | 0.05 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.18 | 1.41 | -14.38% | 15.80% | 125.4% |
| 2 | -7.43 | 0.59 | -9.72% | 10.25% | 81.3% |
| 5 | -5.29 | 0.25 | -6.96% | 7.04% | 55.9% |
| 10 | -3.72 | 0.26 | -5.02% | 5.12% | 40.6% |
| 20 | -2.37 | 0.40 | -3.38% | 3.69% | 29.3% |
| 40 | -1.39 | 0.53 | -2.13% | 2.70% | 21.4% |
| 60 | -0.98 | 0.57 | -1.60% | 2.28% | 18.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | -0.05 | -0.02 | -0.04 | -0.06 | -0.08 | 0.05 | -0.05 | 0.06 | -0.06 | 0.01 | -0.06 | 0.05 | -0.01 | 0.03 | 0.01 | 0.01 | 0.05 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 1.35 | -16.48 | 1.35 | -16.48 | 2.11 | 0.19 |
| 2013 | 0.66 | 3.60 | -15.41 | 3.60 | -15.41 | 0.73 | -1.64 |
| 2014 | 0.16 | 1.17 | -16.01 | 1.17 | -16.01 | 1.51 | 0.20 |
| 2015 | 0.30 | 2.75 | -15.14 | 2.75 | -15.14 | 0.41 | -1.32 |
| 2016 | 0.41 | 1.71 | -12.52 | 1.71 | -12.52 | 0.39 | -1.47 |
| 2017 | 0.34 | 0.99 | -17.64 | 0.99 | -17.64 | 0.84 | -1.38 |
| 2018 | 0.20 | 0.63 | -16.50 | 0.63 | -16.50 | 1.82 | -0.23 |
| 2019 | 0.51 | 2.68 | -13.26 | 2.68 | -13.26 | -0.74 | -2.15 |
| 2020 | 0.07 | 0.40 | -6.44 | 0.40 | -6.44 | 0.43 | -0.57 |
| 2021 | 0.22 | 1.68 | -12.31 | 1.68 | -12.31 | -0.65 | -2.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.41

- Top 1% of name-days: 18% of the gross P&L (11% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 1.35 (return a year 1.51% against 1.67%).
- Against the market: long side 0.59% a year (Sharpe 0.87), short side 1.08% (Sharpe 1.57; positive = its names lagged the market); long share 35%. Raw: long 8.47%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 1.20% | 1.67 | 0.33 |
| mid | 16% | 0.26% | 0.37 | 0.34 |
| high | 12% | 0.21% | 0.33 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NLNK@2011-11-11 | NLNK | 0.042% | 2.5% | 1049 |
| BAS@2005-12-09 | BAS | 0.039% | 2.3% | 1383 |
| AVII@2004-01-02 | SRPT | 0.037% | 2.2% | 2327 |
| PETD@2004-01-02 | PDCE | 0.031% | 1.9% | 2517 |
| ENDP@2004-01-02 | ENDP | -0.029% | -1.7% | 1948 |
| NNBR@2004-02-06 | NNBR | 0.029% | 1.7% | 1153 |
| HLF@2004-12-16 | HLF | 0.028% | 1.7% | 2517 |
| DPII@2004-01-02 | INFI | 0.027% | 1.6% | 962 |
| NVAX@2004-01-02 | NVAX | 0.026% | 1.5% | 984 |
| MGNX@2013-10-10 | MGNX | 0.025% | 1.5% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00075 | 281.1% | 0.2100% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00105 | 171.6% | -0.1808% | -1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00088 | 199.7% | 0.1761% | 1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00127 | 134.8% | 0.1708% | 1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00089 | 168.1% | 0.1493% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00097 | 130.0% | 0.1255% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 130.4% | 0.1222% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00095 | 109.7% | 0.1037% | 0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00103 | 99.8% | -0.1024% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00107 | 95.2% | 0.1018% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.30 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **67,111**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
