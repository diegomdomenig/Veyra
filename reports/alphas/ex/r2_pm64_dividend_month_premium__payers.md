# r2_pm64_dividend_month_premium__payers

Main within regular payers only (non-payers out of the book).

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.21 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.23 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 240% / 12% / 107% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -1.69 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.04 |
| Sharpe, net, traded one session later | -1.25 |
| Sharpe, net of the cost model ($100M) | -2.11 |
| annual return, net of 5 bps | -1.54% |
| daily turnover | 9.1% |
| cost-model cost a year | 2.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.16% / 0.01% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.03 |
| residual Sharpe after momentum and reversal | 0.21 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.02 |
| rank IC x 100 | -0.17 | -0.19 |
| IC t-stat | -1.69 | -1.81 |
| P&L t-stat, gross, unsmoothed | 0.83 | 0.10 |
| Sharpe, gross, best-net half-life | -0.12 | -0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.22 | -1.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.21** | 0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.26 | 0.21 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.05 | -0.04 | -0.10 | 0.09 | -0.01 | 0.03 | -0.13 | -0.02 | 0.03 | 0.08 | 0.01 | 0.06 | -0.00 | 0.07 | 0.06 | -1.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.04 | 0.26 | -1.98% | 1.97% | 15.7% |
| 2 | -1.71 | 0.09 | -1.69% | 1.53% | 12.1% |
| 5 | -1.67 | 0.05 | -1.64% | 1.44% | 11.5% |
| 10 | -1.67 | 0.04 | -1.65% | 1.43% | 11.4% |
| 20 | -1.64 | -0.04 | -1.68% | 1.39% | 11.0% |
| 40 | -1.38 | -0.06 | -1.59% | 1.27% | 10.1% |
| 60 | -1.22 | -0.12 | -1.54% | 1.14% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.20 | -0.24 | -0.27 | -0.26 | -0.27 | -0.30 | -0.28 | -0.27 | -0.26 | -0.26 | -0.24 | -0.23 | -0.25 | -0.26 | -0.27 | -0.26 | -0.26 | -0.22 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 1.51 | -0.89 | 1.51 | -0.89 | -0.30 | -1.41 |
| 2013 | -0.20 | 1.19 | -1.51 | 1.19 | -1.51 | -0.38 | -1.70 |
| 2014 | -0.47 | 1.29 | -1.59 | 1.29 | -1.59 | -1.13 | -2.61 |
| 2015 | -0.34 | -0.68 | -3.02 | -0.68 | -3.02 | 0.19 | -1.20 |
| 2016 | -0.49 | -0.24 | -2.40 | -0.24 | -2.40 | -0.08 | -1.20 |
| 2017 | -0.04 | -1.15 | -3.49 | -1.15 | -3.49 | -0.14 | -1.49 |
| 2018 | -0.10 | -0.94 | -3.13 | -0.94 | -3.13 | 2.13 | 0.83 |
| 2019 | 0.17 | -0.32 | -2.88 | -0.32 | -2.88 | -0.46 | -1.71 |
| 2020 | 0.51 | 0.79 | -0.87 | 0.79 | -0.87 | -0.52 | -1.18 |
| 2021 | -0.58 | 1.40 | -1.15 | 1.40 | -1.15 | -0.19 | -1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: 240% of the gross P&L (12% of the absolute contributions); top 10 names: 107%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.22% against 0.25%).
- Against the market: long side 0.03% a year (Sharpe 0.01), short side 0.22% (Sharpe 0.10; positive = its names lagged the market); long share 13%. Raw: long 7.89%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.13% | 0.20 | 0.29 |
| mid | -69% | -0.17% | -0.27 | 0.29 |
| high | 116% | 0.29% | 0.45 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CODI@2006-05-11 | CODI | 0.065% | 26.3% | 2411 |
| SSW@2005-08-09 | ATCO | 0.055% | 22.0% | 2517 |
| IHP@2004-01-02 | DIN | -0.052% | -20.8% | 1919 |
| SM@2004-01-02 | SM | 0.043% | 17.5% | 2307 |
| AVGO@2009-08-06 | AVGO | 0.041% | 16.6% | 2517 |
| TRGP@2010-12-07 | TRGP | 0.039% | 15.9% | 2505 |
| CNSL@2005-07-22 | CNSL | 0.038% | 15.5% | 1865 |
| METH@2004-01-09 | MEI | -0.034% | -13.6% | 2055 |
| MWD@2004-01-02 | MS | 0.034% | 13.6% | 2517 |
| OKE@2004-01-02 | OKE | 0.034% | 13.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00307 | 76.6% | 0.2352% | 9.5% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00224 | 85.2% | 0.1908% | 7.7% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | 0.00329 | 57.1% | 0.1881% | 7.6% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00266 | 69.6% | 0.1849% | 7.5% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00355 | 48.1% | 0.1709% | 6.9% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00269 | -58.4% | -0.1570% | -6.3% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00235 | 62.9% | 0.1480% | 6.0% |  |
| 2020-03-18 | SKYW@2004-01-02 | SKYW | 0.00322 | -44.8% | -0.1443% | -5.8% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.00319 | -44.2% | -0.1411% | -5.7% |  |
| 2020-03-19 | SKYW@2004-01-02 | SKYW | 0.00316 | 43.7% | 0.1378% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.29 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **57,612**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
