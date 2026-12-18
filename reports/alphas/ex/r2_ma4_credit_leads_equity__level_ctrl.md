# r2_ma4_credit_leads_equity__level_ctrl

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: control: the within-industry credit exposure Bw(CRD) alone, no shock (its P&L is the credit-beta book the main score times).

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.51** |
| Sharpe, gross, unsmoothed | -0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.39 / -0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.53 / -0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 11% / 11% |
| rank IC (1 session ahead), mean | -0.0036 |
| IC information ratio, annualised | -0.97 |
| IC t-stat (Newey-West, 10 lags) | -3.05 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0036 / -3.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.61 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.79 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.81 |
| Sharpe, net, traded one session later | -0.81 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -1.59% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / -1.13% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.51 | -0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.51 | -0.12 |
| residual Sharpe after momentum and reversal | -0.39 | -0.26 |
| Sharpe, gross, returns clipped at ±30% | -0.53 | -0.15 |
| rank IC x 100 | -0.36 | -0.42 |
| IC t-stat | -3.05 | -2.32 |
| P&L t-stat, gross, unsmoothed | -1.61 | -0.37 |
| Sharpe, gross, best-net half-life | -0.53 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.79 | -0.27 |
| best-net half-life | 10 | 10 |
| style R² | 0.56 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.51 | **-0.39** | -0.26 | 0.02 | 0.34 |
| unsmoothed (h0) | -0.51 | -0.39 | -0.26 | 0.02 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.26 | -0.22 | 0.06 | -0.11 | 0.10 | -0.53 | -0.07 | -0.48 | 0.01 | 0.31 | 0.42 | 0.33 | 0.41 | -0.30 | 0.56 | -1.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | -0.51 | -1.64% | 0.37% | 2.9% |
| 2 | -0.80 | -0.52 | -1.61% | 0.31% | 2.5% |
| 5 | -0.80 | -0.53 | -1.59% | 0.29% | 2.3% |
| 10 | -0.79 | -0.53 | -1.59% | 0.27% | 2.1% |
| 20 | -0.82 | -0.57 | -1.64% | 0.25% | 2.0% |
| 40 | -0.87 | -0.62 | -1.74% | 0.24% | 1.9% |
| 60 | -0.89 | -0.65 | -1.79% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.36 | -0.36 | -0.35 | -0.35 | -0.36 | -0.36 | -0.34 | -0.34 | -0.33 | -0.32 | -0.33 | -0.33 | -0.33 | -0.33 | -0.34 | -0.34 | -0.35 | -0.35 | -0.36 | -0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | 0.57 | 0.05 | 0.57 | 0.05 | 0.76 | 0.32 |
| 2013 | -0.22 | -0.15 | -0.77 | -0.15 | -0.77 | 0.07 | -0.46 |
| 2014 | -0.23 | -0.95 | -1.42 | -0.95 | -1.42 | -0.93 | -1.34 |
| 2015 | -1.43 | -1.95 | -2.18 | -1.95 | -2.18 | -2.00 | -2.19 |
| 2016 | 0.19 | 0.71 | 0.47 | 0.71 | 0.47 | 0.72 | 0.52 |
| 2017 | -0.01 | -1.00 | -1.49 | -1.00 | -1.49 | -0.92 | -1.31 |
| 2018 | -0.36 | -1.14 | -1.59 | -1.14 | -1.59 | -1.14 | -1.51 |
| 2019 | -0.52 | -0.50 | -0.82 | -0.50 | -0.82 | -0.70 | -0.99 |
| 2020 | -0.87 | -1.04 | -1.26 | -1.04 | -1.26 | -1.25 | -1.45 |
| 2021 | 0.13 | 0.53 | 0.25 | 0.53 | 0.25 | 0.59 | 0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.51

- Top 1% of name-days: 18% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe -0.53 (return a year -1.08% against -1.03%).
- Against the market: long side 0.15% a year (Sharpe 0.10), short side -1.16% (Sharpe -1.03; positive = its names lagged the market); long share -15%. Raw: long 8.01%, short -9.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | -0.39% | -0.48 | 0.31 |
| mid | 21% | -0.21% | -0.23 | 0.33 |
| high | 41% | -0.42% | -0.35 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.054% | -5.3% | 2285 |
| EXAS@2004-01-02 | EXAS | -0.043% | 4.2% | 2475 |
| SM@2004-01-02 | SM | 0.037% | -3.6% | 2307 |
| NFLX@2004-01-02 | NFLX | -0.035% | 3.4% | 2517 |
| BYD@2004-01-02 | BYD | -0.032% | 3.2% | 2517 |
| PTCT@2013-06-20 | PTCT | -0.030% | 2.9% | 1509 |
| RNG@2013-09-27 | RNG | -0.030% | 2.9% | 1299 |
| PENN@2004-01-02 | PENN | -0.030% | 2.9% | 2517 |
| EQT@2004-01-02 | EQT | 0.030% | -2.9% | 2517 |
| EOG@2004-01-02 | EOG | -0.029% | 2.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00188 | 88.3% | -0.1659% | 1.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00183 | -84.5% | 0.1550% | -1.5% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00104 | 134.8% | 0.1396% | -1.4% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00159 | -86.4% | 0.1369% | -1.3% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00074 | 171.6% | 0.1273% | -1.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00120 | 103.9% | 0.1251% | -1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00106 | 112.2% | -0.1189% | 1.2% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00121 | 91.1% | -0.1106% | 1.1% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.00174 | -60.9% | 0.1062% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00109 | 95.2% | 0.1034% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.32 | -0.59 |

## Trials

Trials in this window, every evaluation counted: **14,884**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
