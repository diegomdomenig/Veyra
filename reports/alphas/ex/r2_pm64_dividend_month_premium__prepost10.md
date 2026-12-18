# r2_pm64_dividend_month_premium__prepost10

Main plus -1 for the 10 sessions from the actual ex-date (catalogue's post-ex leg).

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.08** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.02 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.04 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1025% / 16% / 33% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -1.59 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.88 |
| Sharpe, net, traded one session later | -1.25 |
| Sharpe, net of the cost model ($100M) | -2.27 |
| annual return, net of 5 bps | -1.29% |
| daily turnover | 8.3% |
| cost-model cost a year | 2.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / 0.11% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | -0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.08 | -0.02 |
| residual Sharpe after momentum and reversal | 0.02 | -0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | -0.03 |
| rank IC x 100 | -0.13 | -0.14 |
| IC t-stat | -1.59 | -1.66 |
| P&L t-stat, gross, unsmoothed | 0.25 | -0.06 |
| Sharpe, gross, best-net half-life | 0.01 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.22 | -1.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.08 | **0.02** | 0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.08 | 0.02 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.02 | 0.07 | -0.03 | 0.02 | 0.09 | 0.14 | -0.07 | 0.07 | -0.02 | -0.05 | -0.07 | -0.07 | -0.05 | 0.12 | 0.04 | -1.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.88 | 0.08 | -2.76% | 2.59% | 20.5% |
| 2 | -2.46 | -0.09 | -2.37% | 2.04% | 16.2% |
| 5 | -2.11 | 0.00 | -2.00% | 1.76% | 14.0% |
| 10 | -1.86 | 0.05 | -1.78% | 1.58% | 12.6% |
| 20 | -1.69 | 0.04 | -1.72% | 1.51% | 11.9% |
| 40 | -1.43 | 0.02 | -1.51% | 1.28% | 10.2% |
| 60 | -1.22 | 0.01 | -1.29% | 1.05% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.16 | -0.15 | -0.10 | -0.01 | 0.06 | 0.04 | 0.07 | 0.03 | -0.00 | -0.05 | -0.06 | -0.08 | -0.05 | -0.08 | -0.06 | -0.06 | -0.06 | -0.09 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 1.87 | -1.40 | 1.87 | -1.40 | -0.21 | -1.55 |
| 2013 | 0.22 | 1.40 | -2.24 | 1.40 | -2.24 | 0.38 | -0.93 |
| 2014 | -0.08 | 0.32 | -3.50 | 0.32 | -3.50 | -0.64 | -2.35 |
| 2015 | -0.18 | -0.75 | -3.72 | -0.75 | -3.72 | 1.37 | -0.01 |
| 2016 | -0.21 | 0.22 | -2.91 | 0.22 | -2.91 | -0.56 | -1.86 |
| 2017 | -0.16 | -0.98 | -4.01 | -0.98 | -4.01 | 1.04 | -0.49 |
| 2018 | 0.10 | -1.62 | -4.72 | -1.62 | -4.72 | 0.41 | -1.18 |
| 2019 | -0.47 | -0.56 | -3.85 | -0.56 | -3.85 | 0.04 | -1.32 |
| 2020 | 0.11 | 0.45 | -1.41 | 0.45 | -1.41 | -0.10 | -0.87 |
| 2021 | -0.46 | 0.57 | -2.74 | 0.57 | -2.74 | -1.20 | -2.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.08

- Top 1% of name-days: 1025% of the gross P&L (16% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.04% against 0.07%).
- Against the market: long side -0.01% a year (Sharpe -0.01), short side 0.09% (Sharpe 0.04; positive = its names lagged the market); long share -13%. Raw: long 7.86%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 172% | 0.13% | 0.20 | 0.30 |
| mid | -190% | -0.14% | -0.23 | 0.30 |
| high | 118% | 0.09% | 0.14 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CODI@2006-05-11 | CODI | 0.051% | 69.8% | 2411 |
| SSW@2005-08-09 | ATCO | 0.042% | 57.0% | 2517 |
| IHP@2004-01-02 | DIN | -0.041% | -56.4% | 2517 |
| CNSL@2005-07-22 | CNSL | 0.039% | 52.9% | 1865 |
| X@2004-01-02 | X | 0.036% | 49.7% | 2517 |
| VMI@2004-01-02 | VMI | -0.035% | -48.5% | 2517 |
| RBC@2004-01-02 | RRX | -0.035% | -47.2% | 2517 |
| SFL@2004-06-17 | SFL | 0.033% | 45.7% | 2517 |
| LECO@2004-01-02 | LECO | -0.033% | -45.7% | 2517 |
| FMC@2004-01-02 | FMC | -0.033% | -44.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-07-08 | NGHC@2014-02-20 | NGHC | -0.00301 | 65.8% | -0.1980% | -27.1% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00218 | 69.6% | 0.1515% | 20.7% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00196 | 76.6% | 0.1502% | 20.6% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00166 | 85.2% | 0.1414% | 19.4% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00284 | 48.1% | 0.1366% | 18.7% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00231 | -58.4% | -0.1351% | -18.5% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | 0.00226 | 57.1% | 0.1289% | 17.6% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00166 | 71.5% | 0.1184% | 16.2% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00163 | 71.9% | 0.1172% | 16.0% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00185 | 62.9% | 0.1163% | 15.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.26 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **57,444**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
