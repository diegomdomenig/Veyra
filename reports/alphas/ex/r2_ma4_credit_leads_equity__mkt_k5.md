# r2_ma4_credit_leads_equity__mkt_k5

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: IMP_orth(CRD; 5), un-demeaned exposure, market (and style) neutral.

Family MA, catalogue idea MA4; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.58 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 11% / 11% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 1.04 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.51 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 8.9% |
| cost-model cost a year | 3.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 0.32% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 84% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.80.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.41 |
| residual Sharpe after momentum and reversal | 0.64 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.40 |
| rank IC x 100 | 0.16 | 0.24 |
| IC t-stat | 1.04 | 1.05 |
| P&L t-stat, gross, unsmoothed | 1.64 | 1.24 |
| Sharpe, gross, best-net half-life | 0.46 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.15 |
| best-net half-life | 60 | 40 |
| style R² | 0.31 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.64** | 0.02 | -0.07 | 0.02 |
| unsmoothed (h0) | 0.58 | 0.64 | 0.02 | -0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.20 | 0.13 | 0.01 | 0.01 | -0.02 | 0.41 | 0.09 | 0.31 | 0.03 | -0.27 | -0.34 | -0.30 | -0.30 | 0.21 | 0.31 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.51 | 0.58 | -4.19% | 5.51% | 43.7% |
| 2 | -1.52 | 0.15 | -4.17% | 4.33% | 34.3% |
| 5 | -1.02 | 0.35 | -2.73% | 3.42% | 27.2% |
| 10 | -0.96 | 0.15 | -2.55% | 2.68% | 21.3% |
| 20 | -0.54 | 0.27 | -1.43% | 1.90% | 15.0% |
| 40 | -0.09 | 0.46 | -0.25% | 1.32% | 10.5% |
| 60 | -0.01 | 0.46 | -0.03% | 1.13% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | -0.00 | 0.17 | -0.20 | -0.22 | 0.04 | 0.00 | -0.06 | -0.12 | -0.06 | -0.04 | 0.02 | 0.02 | -0.23 | -0.19 | -0.03 | -0.04 | 0.10 | 0.09 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.52 | -1.28 | -4.80 | -1.28 | -4.80 | -0.19 | -1.00 |
| 2013 | 0.03 | 0.50 | -3.57 | 0.50 | -3.57 | -0.52 | -1.70 |
| 2014 | 0.06 | 0.54 | -2.14 | 0.54 | -2.14 | 1.72 | 1.23 |
| 2015 | 0.78 | 0.61 | -1.30 | 0.61 | -1.30 | -0.14 | -0.69 |
| 2016 | 0.54 | 1.49 | -0.18 | 1.49 | -0.18 | 0.24 | -0.20 |
| 2017 | 0.05 | 0.51 | -1.89 | 0.51 | -1.89 | 0.02 | -0.52 |
| 2018 | 0.33 | 1.38 | -0.51 | 1.38 | -0.51 | 0.05 | -0.56 |
| 2019 | 0.03 | 0.18 | -1.37 | 0.18 | -1.37 | 1.09 | 0.86 |
| 2020 | 0.08 | 0.97 | -0.61 | 0.97 | -0.61 | 1.61 | 1.38 |
| 2021 | 0.20 | 0.14 | -2.25 | 0.14 | -2.25 | -0.35 | -0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: 46% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.57% against 1.58%).
- Against the market: long side 1.33% a year (Sharpe 0.86), short side 0.25% (Sharpe 0.16; positive = its names lagged the market); long share 84%. Raw: long 9.21%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.04% | -0.04 | 0.31 |
| mid | 58% | 0.91% | 0.76 | 0.33 |
| high | 45% | 0.71% | 0.49 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WTW@2004-01-02 | WW | 0.037% | 2.3% | 2411 |
| CARA@2014-01-31 | CARA | 0.035% | 2.2% | 1257 |
| LL@2007-11-09 | LL | 0.035% | 2.2% | 2075 |
| IGT@2004-01-02 | IGT | -0.030% | -1.9% | 2517 |
| FCX@2004-01-02 | FCX | -0.029% | -1.8% | 2497 |
| X@2004-01-02 | X | 0.029% | 1.8% | 2517 |
| SPPI@2004-01-02 | SPPI | 0.027% | 1.7% | 1592 |
| BLUE@2013-06-19 | BLUE | 0.027% | 1.7% | 1551 |
| SBGI@2004-01-02 | SBGI | 0.026% | 1.6% | 2517 |
| TWP@2004-01-02 | TREX | 0.025% | 1.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00163 | 134.8% | -0.2199% | -1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00185 | 103.9% | 0.1922% | 1.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00214 | -84.5% | 0.1813% | 1.2% | yes |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00201 | 88.3% | -0.1780% | -1.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00164 | 92.7% | -0.1524% | -1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00083 | 172.2% | -0.1425% | -0.9% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00165 | -86.4% | -0.1421% | -0.9% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00073 | 171.6% | -0.1255% | -0.8% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00168 | 74.1% | 0.1244% | 0.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00182 | 67.9% | 0.1237% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.25 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **16,116**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
