# r2_fq46_intangible_adj_bp__vs

The main score sized by inverse volatility.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.25 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 154% / 11% / -2% |
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -0.90 |
| IC t-stat (Newey-West, 10 lags) | -2.69 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0031 / -2.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / -0.14% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.28 | 0.30 |
| residual Sharpe after momentum and reversal | 0.64 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.25 |
| rank IC x 100 | -0.31 | -0.49 |
| IC t-stat | -2.69 | -3.01 |
| P&L t-stat, gross, unsmoothed | 0.77 | 0.91 |
| Sharpe, gross, best-net half-life | 0.28 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | 0.07 |
| best-net half-life | 0 | 0 |
| style R² | 0.64 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.28 | **0.64** | -0.27 | 0.04 | 0.48 |
| unsmoothed (h0) | 0.28 | 0.64 | -0.27 | 0.04 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.20 | -0.14 | -0.07 | 0.12 | -0.02 | -0.62 | -0.08 | -0.44 | -0.12 | 0.36 | 0.56 | 0.31 | 0.21 | -0.30 | 0.64 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.28 | -0.20% | 0.44% | 3.5% |
| 2 | -0.14 | 0.20 | -0.24% | 0.33% | 2.6% |
| 5 | -0.18 | 0.14 | -0.31% | 0.31% | 2.5% |
| 10 | -0.21 | 0.11 | -0.37% | 0.30% | 2.4% |
| 20 | -0.25 | 0.07 | -0.43% | 0.30% | 2.4% |
| 40 | -0.27 | 0.04 | -0.47% | 0.29% | 2.3% |
| 60 | -0.29 | 0.04 | -0.48% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.31 | -0.32 | -0.33 | -0.34 | -0.34 | -0.34 | -0.35 | -0.35 | -0.34 | -0.34 | -0.35 | -0.36 | -0.36 | -0.35 | -0.36 | -0.37 | -0.37 | -0.37 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | 0.35 | -0.07 | 0.35 | -0.07 | 0.35 | -0.07 |
| 2013 | -0.21 | -0.03 | -0.56 | -0.03 | -0.56 | -0.03 | -0.56 |
| 2014 | -0.09 | 0.01 | -0.50 | 0.01 | -0.50 | 0.01 | -0.50 |
| 2015 | -1.01 | -1.23 | -1.58 | -1.23 | -1.58 | -1.23 | -1.58 |
| 2016 | 0.46 | 2.44 | 2.02 | 2.44 | 2.02 | 2.44 | 2.02 |
| 2017 | -0.70 | -1.52 | -2.10 | -1.52 | -2.10 | -1.52 | -2.10 |
| 2018 | -0.34 | -0.37 | -0.83 | -0.37 | -0.83 | -0.37 | -0.83 |
| 2019 | -0.70 | -0.08 | -0.43 | -0.08 | -0.43 | -0.08 | -0.43 |
| 2020 | -0.56 | 0.35 | 0.06 | 0.35 | 0.06 | 0.35 | 0.06 |
| 2021 | 0.24 | 2.15 | 1.79 | 2.15 | 1.79 | 2.15 | 1.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.28

- Top 1% of name-days: 154% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.44% against 0.48%).
- Against the market: long side 0.62% a year (Sharpe 0.40), short side -0.14% (Sharpe -0.11; positive = its names lagged the market); long share 130%. Raw: long 8.51%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 229% | 1.11% | 1.17 | 0.32 |
| mid | -105% | -0.51% | -0.47 | 0.32 |
| high | -24% | -0.12% | -0.13 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DPZ@2004-07-13 | DPZ | -0.043% | -9.0% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.040% | -8.3% | 2517 |
| PCS@2007-04-19 | TMUS | 0.037% | 7.7% | 2517 |
| POOL@2004-01-02 | POOL | -0.036% | -7.4% | 2517 |
| TDG@2006-03-15 | TDG | -0.036% | -7.3% | 2517 |
| BIO@2004-01-02 | BIO | 0.035% | 7.3% | 2517 |
| MSFT@2004-01-02 | MSFT | 0.035% | 7.2% | 2517 |
| BAC@2004-01-02 | BAC | 0.035% | 7.2% | 2517 |
| MWD@2004-01-02 | MS | 0.035% | 7.2% | 2517 |
| MOH@2004-01-02 | MOH | -0.034% | -7.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00054 | 230.9% | 0.1246% | 2.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00041 | 281.1% | -0.1161% | -2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00057 | 171.6% | 0.0984% | 2.0% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | -0.00159 | 58.6% | -0.0931% | -1.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00068 | 130.0% | 0.0889% | 1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00045 | 193.5% | 0.0868% | 1.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00097 | -87.3% | 0.0850% | 1.8% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00072 | 114.4% | -0.0820% | -1.7% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | -0.00119 | 62.4% | -0.0745% | -1.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00056 | 124.5% | 0.0691% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.26 | -0.43 |

## Trials

Trials in this window, every evaluation counted: **48,120**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
