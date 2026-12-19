# r2_fq88_qmj_legs__safe_xcbop

Doubt test: rank of SAFE less its daily fit on the rank of CBOP / A_lag (FQ2a) (variant d).

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.42 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -87% / 11% / -38% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.20 |
| IC t-stat (Newey-West, 10 lags) | 3.55 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 3.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.91 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / -0.08% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | -0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.34 | -0.03 |
| residual Sharpe after momentum and reversal | 0.42 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.04 |
| rank IC x 100 | 0.29 | 0.35 |
| IC t-stat | 3.55 | 3.48 |
| P&L t-stat, gross, unsmoothed | 0.91 | -0.08 |
| Sharpe, gross, best-net half-life | 0.31 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.28 |
| best-net half-life | 2 | 0 |
| style R² | 0.51 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.34 | **0.42** | 0.05 | -0.07 | 0.05 |
| unsmoothed (h0) | 0.34 | 0.42 | 0.05 | -0.07 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.15 | 0.00 | -0.03 | 0.12 | -0.30 | 0.14 | 0.16 | 0.22 | 0.04 | -0.09 | -0.18 | -0.02 | -0.59 | 0.00 | 0.51 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.34 | -0.05% | 0.33% | 2.6% |
| 2 | -0.03 | 0.31 | -0.04% | 0.28% | 2.2% |
| 5 | -0.04 | 0.29 | -0.06% | 0.27% | 2.1% |
| 10 | -0.04 | 0.28 | -0.06% | 0.26% | 2.1% |
| 20 | -0.04 | 0.28 | -0.06% | 0.25% | 2.0% |
| 40 | -0.04 | 0.27 | -0.07% | 0.25% | 2.0% |
| 60 | -0.06 | 0.24 | -0.10% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.28 | 0.27 | 0.27 | 0.27 | 0.26 | 0.26 | 0.26 | 0.26 | 0.25 | 0.24 | 0.24 | 0.24 | 0.24 | 0.24 | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | -1.69 | -2.13 | -1.69 | -2.13 | -1.68 | -2.09 |
| 2013 | -0.37 | -1.92 | -2.37 | -1.92 | -2.37 | -2.02 | -2.42 |
| 2014 | 0.36 | 1.54 | 1.09 | 1.54 | 1.09 | 1.56 | 1.16 |
| 2015 | 0.53 | 1.75 | 1.35 | 1.75 | 1.35 | 1.75 | 1.39 |
| 2016 | 0.25 | 0.65 | 0.28 | 0.65 | 0.28 | 0.59 | 0.25 |
| 2017 | 0.15 | -0.08 | -0.52 | -0.08 | -0.52 | -0.17 | -0.57 |
| 2018 | 0.86 | 2.35 | 1.94 | 2.35 | 1.94 | 2.27 | 1.90 |
| 2019 | 0.03 | -0.81 | -1.22 | -0.81 | -1.22 | -0.81 | -1.17 |
| 2020 | 0.49 | 0.76 | 0.48 | 0.76 | 0.48 | 0.80 | 0.54 |
| 2021 | 0.45 | 0.35 | 0.03 | 0.35 | 0.03 | 0.23 | -0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.34

- Top 1% of name-days: -87% of the gross P&L (11% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.61% against 0.54%).
- Against the market: long side 0.59% a year (Sharpe 0.45), short side -0.05% (Sharpe -0.05; positive = its names lagged the market); long share 110%. Raw: long 8.45%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 218% | 1.17% | 1.08 | 0.33 |
| mid | -41% | -0.22% | -0.20 | 0.32 |
| high | -77% | -0.42% | -0.57 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UBNT@2011-10-14 | UI | -0.051% | -9.5% | 2300 |
| DPZ@2004-07-13 | DPZ | -0.051% | -9.5% | 2477 |
| STX@2004-01-02 | STX | -0.049% | -9.2% | 2517 |
| MCO@2004-01-02 | MCO | -0.049% | -9.1% | 2517 |
| PODD@2007-05-15 | PODD | -0.047% | -8.8% | 2477 |
| RGEN@2004-01-02 | RGEN | 0.045% | 8.4% | 1712 |
| SGMS@2004-01-02 | SGMS | -0.044% | -8.1% | 2358 |
| ENPH@2012-03-30 | ENPH | -0.043% | -8.0% | 705 |
| MPWR@2004-11-19 | MPWR | 0.043% | 8.0% | 2468 |
| TTD@2016-09-21 | TTD | 0.042% | 7.9% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00140 | 199.7% | -0.2793% | -5.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00186 | 121.7% | 0.2262% | 4.2% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00184 | 86.9% | 0.1598% | 3.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00106 | 146.0% | -0.1552% | -2.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00091 | 168.1% | -0.1536% | -2.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00153 | -92.8% | 0.1419% | 2.6% | yes |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00150 | 87.0% | 0.1303% | 2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00070 | 171.6% | -0.1201% | -2.2% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00136 | 81.4% | -0.1104% | -2.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00112 | 97.6% | -0.1098% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.33 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **85,647**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
