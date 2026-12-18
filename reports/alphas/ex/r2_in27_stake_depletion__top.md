# r2_in27_stake_depletion__top

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -DEP, carried (0 where no counted owner sold; no score where none counts); CEO, CFO, COO, president and chair only (variant c), W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.15** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.24 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.20 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -170% / 11% / -4% |
| rank IC (1 session ahead), mean | -0.0041 |
| IC information ratio, annualised | -1.42 |
| IC t-stat (Newey-West, 10 lags) | -4.39 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 35% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.45 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.86% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.05% / -0.26% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.15 | 0.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.15 | 0.06 |
| residual Sharpe after momentum and reversal | 0.24 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | -0.20 | 0.00 |
| rank IC x 100 | -0.41 | -0.54 |
| IC t-stat | -4.39 | -4.42 |
| P&L t-stat, gross, unsmoothed | -0.45 | 0.19 |
| Sharpe, gross, best-net half-life | -0.16 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.16 |
| best-net half-life | 2 | 0 |
| style R² | 0.69 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.15 | **0.24** | -0.29 | -0.04 | 0.49 |
| unsmoothed (h0) | -0.15 | 0.24 | -0.29 | -0.04 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.09 | -0.21 | -0.06 | 0.05 | -0.06 | -0.65 | 0.06 | -0.57 | -0.01 | 0.44 | 0.44 | 0.36 | 0.43 | -0.42 | 0.69 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | -0.15 | -0.88% | 0.35% | 2.7% |
| 2 | -0.45 | -0.16 | -0.86% | 0.30% | 2.4% |
| 5 | -0.46 | -0.18 | -0.87% | 0.28% | 2.2% |
| 10 | -0.48 | -0.20 | -0.90% | 0.27% | 2.2% |
| 20 | -0.50 | -0.23 | -0.93% | 0.26% | 2.1% |
| 40 | -0.52 | -0.25 | -0.98% | 0.25% | 2.0% |
| 60 | -0.54 | -0.27 | -1.01% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.41 | -0.41 | -0.41 | -0.41 | -0.42 | -0.42 | -0.42 | -0.42 | -0.41 | -0.41 | -0.41 | -0.40 | -0.40 | -0.41 | -0.40 | -0.40 | -0.41 | -0.41 | -0.42 | -0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 1.68 | 1.23 | 1.68 | 1.23 | 1.54 | 1.14 |
| 2013 | -0.18 | 0.48 | -0.09 | 0.48 | -0.09 | 0.42 | -0.11 |
| 2014 | -0.81 | -2.69 | -3.17 | -2.69 | -3.17 | -2.66 | -3.10 |
| 2015 | -0.85 | -1.86 | -2.18 | -1.86 | -2.18 | -1.83 | -2.12 |
| 2016 | 0.31 | 2.58 | 2.25 | 2.58 | 2.25 | 2.59 | 2.28 |
| 2017 | -0.67 | -1.77 | -2.20 | -1.77 | -2.20 | -1.84 | -2.24 |
| 2018 | -0.50 | -0.64 | -1.00 | -0.64 | -1.00 | -0.67 | -1.00 |
| 2019 | -0.35 | 0.79 | 0.48 | 0.79 | 0.48 | 0.73 | 0.44 |
| 2020 | -0.75 | -0.95 | -1.17 | -0.95 | -1.17 | -0.91 | -1.12 |
| 2021 | -0.32 | 0.52 | 0.27 | 0.52 | 0.27 | 0.50 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.15

- Top 1% of name-days: -170% of the gross P&L (11% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -0.37% against -0.28%).
- Against the market: long side -0.03% a year (Sharpe -0.04), short side -0.26% (Sharpe -0.20; positive = its names lagged the market); long share 10%. Raw: long 7.85%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -143% | 0.41% | 0.47 | 0.32 |
| mid | 209% | -0.59% | -0.56 | 0.33 |
| high | 35% | -0.10% | -0.12 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.051% | -18.1% | 2285 |
| SIVB@2004-01-02 | SIVB | -0.038% | 13.2% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.035% | -12.4% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.035% | 12.4% | 1471 |
| TDG@2006-03-15 | TDG | -0.034% | 11.9% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.032% | -11.1% | 1843 |
| STMP@2004-01-02 |  | -0.032% | 11.1% | 2475 |
| SGMS@2004-01-02 | SGMS | 0.031% | -10.9% | 2517 |
| MU@2004-01-02 | MU | 0.030% | -10.6% | 2517 |
| MHO@2004-01-02 | MHO | -0.030% | 10.4% | 2327 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00188 | 146.0% | -0.2739% | 9.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00079 | 281.1% | -0.2234% | 7.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00083 | 199.7% | 0.1658% | -5.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00133 | 119.6% | -0.1592% | 5.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00091 | 170.8% | -0.1547% | 5.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00135 | 103.9% | 0.1408% | -5.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00097 | 134.8% | 0.1303% | -4.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00070 | 171.6% | 0.1203% | -4.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00051 | 230.9% | 0.1174% | -4.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00101 | 112.2% | -0.1131% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.45 | -0.46 |

## Trials

Trials in this window, every evaluation counted: **63,618**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
