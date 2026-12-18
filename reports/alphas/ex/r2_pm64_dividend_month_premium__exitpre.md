# r2_pm64_dividend_month_premium__exitpre

Main, out the day before the predicted ex-date (2-20 sessions ahead, not held over it).

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.05 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.10 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 790% / 15% / 28% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.58 |
| IC t-stat (Newey-West, 10 lags) | -1.97 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.23 |
| Sharpe, net, traded one session later | -1.29 |
| Sharpe, net of the cost model ($100M) | -2.19 |
| annual return, net of 5 bps | -1.59% |
| daily turnover | 9.2% |
| cost-model cost a year | 2.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / -0.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | -0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.12 | -0.04 |
| residual Sharpe after momentum and reversal | 0.05 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | -0.04 |
| rank IC x 100 | -0.21 | -0.22 |
| IC t-stat | -1.97 | -2.15 |
| P&L t-stat, gross, unsmoothed | 0.39 | -0.14 |
| Sharpe, gross, best-net half-life | -0.14 | -0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.24 | -1.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.12 | **0.05** | 0.02 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.12 | 0.05 | 0.02 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.08 | 0.11 | -0.10 | 0.06 | 0.09 | 0.22 | -0.12 | 0.10 | 0.01 | -0.09 | -0.11 | -0.08 | -0.11 | 0.22 | 0.12 | -1.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.23 | 0.12 | -2.02% | 1.88% | 14.9% |
| 2 | -1.81 | 0.06 | -1.69% | 1.49% | 11.9% |
| 5 | -1.78 | 0.01 | -1.67% | 1.43% | 11.4% |
| 10 | -1.78 | -0.02 | -1.70% | 1.43% | 11.4% |
| 20 | -1.70 | -0.09 | -1.73% | 1.40% | 11.1% |
| 40 | -1.41 | -0.09 | -1.64% | 1.28% | 10.2% |
| 60 | -1.24 | -0.14 | -1.59% | 1.16% | 9.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.20 | -0.26 | -0.25 | -0.25 | -0.24 | -0.27 | -0.29 | -0.28 | -0.24 | -0.25 | -0.23 | -0.25 | -0.27 | -0.27 | -0.28 | -0.26 | -0.28 | -0.28 | -0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.35 | 1.39 | -1.19 | 1.39 | -1.19 | 0.02 | -1.21 |
| 2013 | -0.09 | 1.23 | -1.63 | 1.23 | -1.63 | 0.18 | -1.15 |
| 2014 | -0.48 | 1.10 | -1.88 | 1.10 | -1.88 | -1.49 | -3.10 |
| 2015 | -0.44 | -0.98 | -3.51 | -0.98 | -3.51 | 0.44 | -1.06 |
| 2016 | -0.49 | -0.33 | -2.69 | -0.33 | -2.69 | -0.32 | -1.59 |
| 2017 | -0.07 | -1.21 | -3.64 | -1.21 | -3.64 | -0.30 | -1.76 |
| 2018 | -0.10 | -1.43 | -3.74 | -1.43 | -3.74 | 2.60 | 1.21 |
| 2019 | -0.25 | -0.43 | -2.95 | -0.43 | -2.95 | -0.75 | -2.07 |
| 2020 | 0.71 | 1.13 | -0.45 | 1.13 | -0.45 | -0.21 | -0.81 |
| 2021 | -0.59 | 0.68 | -1.88 | 0.68 | -1.88 | -1.13 | -1.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.12

- Top 1% of name-days: 790% of the gross P&L (15% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.09% against 0.11%).
- Against the market: long side 0.00% a year (Sharpe 0.00), short side 0.11% (Sharpe 0.06; positive = its names lagged the market); long share 2%. Raw: long 7.87%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.06% | 0.09 | 0.30 |
| mid | -172% | -0.19% | -0.32 | 0.30 |
| high | 220% | 0.24% | 0.42 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CODI@2006-05-11 | CODI | 0.056% | 50.6% | 2411 |
| SSW@2005-08-09 | ATCO | 0.041% | 37.4% | 2517 |
| IHP@2004-01-02 | DIN | -0.040% | -36.7% | 2517 |
| AVGO@2009-08-06 | AVGO | 0.037% | 33.3% | 2517 |
| CNSL@2005-07-22 | CNSL | 0.036% | 33.0% | 1865 |
| SABR@2014-04-17 | SABR | -0.033% | -30.3% | 1701 |
| METH@2004-01-09 | MEI | -0.033% | -30.3% | 2055 |
| VMI@2004-01-02 | VMI | -0.032% | -28.8% | 2517 |
| LECO@2004-01-02 | LECO | -0.031% | -28.6% | 2517 |
| SFL@2004-06-17 | SFL | 0.031% | 28.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00268 | 76.6% | 0.2054% | 18.7% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00218 | 85.2% | 0.1858% | 16.9% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00246 | 69.6% | 0.1710% | 15.6% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | 0.00280 | 57.1% | 0.1602% | 14.6% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00243 | 62.9% | 0.1530% | 13.9% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00293 | 48.1% | 0.1411% | 12.8% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00241 | -58.4% | -0.1411% | -12.8% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00177 | 71.9% | 0.1271% | 11.6% |  |
| 2020-03-18 | SKYW@2004-01-02 | SKYW | 0.00278 | -44.8% | -0.1247% | -11.3% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.00278 | -44.2% | -0.1230% | -11.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.31 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **57,388**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
