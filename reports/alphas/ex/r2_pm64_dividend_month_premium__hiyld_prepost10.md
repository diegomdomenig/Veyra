# r2_pm64_dividend_month_premium__hiyld_prepost10

Top-third yield payers, plus -1 for the 10 sessions from the actual ex-date.

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.92 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 105% / 27% / 42% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.32 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0033 / 2.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.22 |
| Sharpe, net, traded one session later | -0.71 |
| Sharpe, net of the cost model ($100M) | -1.42 |
| annual return, net of 5 bps | -1.09% |
| daily turnover | 7.7% |
| cost-model cost a year | 2.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.27% / 0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.49.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.93 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.93 |
| residual Sharpe after momentum and reversal | 0.92 | 0.98 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.95 |
| rank IC x 100 | 0.15 | 0.16 |
| IC t-stat | 1.32 | 1.65 |
| P&L t-stat, gross, unsmoothed | 2.87 | 2.94 |
| Sharpe, gross, best-net half-life | 0.08 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 | -0.75 |
| best-net half-life | 60 | 5 |
| style R² | 0.20 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.92** | 0.02 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.93 | 0.92 | 0.02 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.10 | 0.11 | -0.02 | -0.03 | 0.04 | 0.39 | -0.05 | 0.18 | 0.04 | -0.24 | -0.22 | -0.16 | -0.16 | 0.19 | 0.20 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.22 | 0.93 | -1.70% | 2.73% | 21.6% |
| 2 | -0.91 | 0.74 | -1.24% | 2.01% | 16.0% |
| 5 | -0.79 | 0.62 | -1.09% | 1.68% | 13.4% |
| 10 | -0.81 | 0.38 | -1.17% | 1.46% | 11.6% |
| 20 | -0.86 | 0.17 | -1.31% | 1.33% | 10.6% |
| 40 | -0.72 | 0.13 | -1.17% | 1.13% | 9.0% |
| 60 | -0.65 | 0.08 | -1.09% | 0.97% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.13 | 0.11 | 0.12 | 0.20 | 0.20 | 0.23 | 0.23 | 0.18 | 0.11 | 0.08 | 0.02 | -0.03 | -0.01 | -0.06 | -0.08 | -0.04 | -0.07 | -0.05 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 4.03 | 1.53 | 4.03 | 1.53 | 0.31 | -0.61 |
| 2013 | 0.25 | 3.33 | 0.56 | 3.33 | 0.56 | 1.22 | 0.38 |
| 2014 | -0.12 | 0.15 | -2.49 | 0.15 | -2.49 | -0.61 | -1.56 |
| 2015 | 0.10 | -1.09 | -3.32 | -1.09 | -3.32 | 0.20 | -0.54 |
| 2016 | 0.10 | -0.45 | -2.54 | -0.45 | -2.54 | -1.10 | -1.88 |
| 2017 | 0.16 | -0.36 | -2.68 | -0.36 | -2.68 | 1.45 | 0.61 |
| 2018 | 0.41 | -0.17 | -2.48 | -0.17 | -2.48 | 0.60 | -0.27 |
| 2019 | -0.14 | 1.54 | -0.79 | 1.54 | -0.79 | 1.04 | 0.28 |
| 2020 | 0.22 | 1.93 | 0.56 | 1.93 | 0.56 | -0.36 | -0.82 |
| 2021 | 0.05 | 0.86 | -1.37 | 0.86 | -1.37 | -1.15 | -1.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: 105% of the gross P&L (27% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.29% against 1.28%).
- Against the market: long side 0.76% a year (Sharpe 0.24), short side 0.52% (Sharpe 0.17; positive = its names lagged the market); long share 59%. Raw: long 8.63%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.50% | 0.54 | 0.32 |
| mid | 12% | 0.15% | 0.16 | 0.30 |
| high | 49% | 0.63% | 0.73 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CODI@2006-05-11 | CODI | 0.113% | 8.8% | 2411 |
| TRGP@2010-12-07 | TRGP | 0.099% | 7.7% | 2517 |
| SSW@2005-08-09 | ATCO | 0.092% | 7.2% | 2517 |
| CNSL@2005-07-22 | CNSL | 0.092% | 7.1% | 1865 |
| SFL@2004-06-17 | SFL | 0.090% | 7.0% | 2517 |
| BGS@2007-05-23 | BGS | 0.078% | 6.1% | 2517 |
| IHP@2004-01-02 | DIN | -0.078% | -6.1% | 2517 |
| CVI@2007-10-23 | CVI | -0.070% | -5.5% | 2517 |
| SU@2004-01-02 | SU | 0.066% | 5.2% | 2517 |
| HPQ@2004-01-02 | HPQ | 0.061% | 4.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-17 | TK@2004-01-02 | TK | 0.00584 | -58.4% | -0.3412% | -2.7% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00619 | 48.1% | 0.2981% | 2.3% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.00605 | 46.9% | -0.2835% | -2.2% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00314 | 85.2% | 0.2677% | 2.1% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | -0.00302 | 73.1% | -0.2205% | -1.7% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00434 | -50.5% | -0.2190% | -1.7% |  |
| 2015-03-25 | KRFT@2012-10-02 | KRFT | 0.00580 | 35.6% | 0.2068% | 1.6% |  |
| 2013-12-16 | LSI@2004-01-02 | LSI | 0.00525 | 38.6% | 0.2026% | 1.6% |  |
| 2020-03-09 | PTEN@2004-01-02 | PTEN | -0.00411 | -44.7% | 0.1835% | 1.4% |  |
| 2019-10-30 | QUAD@2010-07-06 | QUAD | 0.00306 | -57.0% | -0.1743% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.12 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **58,886**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
