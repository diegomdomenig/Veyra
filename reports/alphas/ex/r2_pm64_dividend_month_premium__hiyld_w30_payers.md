# r2_pm64_dividend_month_premium__hiyld_w30_payers

Top-third yield payers only (others out of the book), window 1-30 sessions.

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.29** |
| Sharpe, gross, unsmoothed | 1.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.25 / 1.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.32 / 1.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 6% / 11% / 11% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 3.02 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0056 / 4.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.08 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -1.41 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 11.3% |
| cost-model cost a year | 3.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / 0.90% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.29 | 1.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.29 | 1.32 |
| residual Sharpe after momentum and reversal | 1.25 | 1.34 |
| Sharpe, gross, returns clipped at ±30% | 1.32 | 1.36 |
| rank IC x 100 | 0.18 | 0.18 |
| IC t-stat | 3.02 | 3.05 |
| P&L t-stat, gross, unsmoothed | 4.08 | 3.97 |
| Sharpe, gross, best-net half-life | 1.21 | 1.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.26 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.29 | **1.25** | 0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 1.29 | 1.25 | 0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.02 | -0.01 | -0.02 | -0.01 | -0.02 | 0.05 | -0.01 | 0.00 | 0.04 | 0.04 | -0.02 | 0.04 | -0.01 | -0.00 | 0.02 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 1.29 | -0.11% | 1.91% | 15.1% |
| 2 | 0.15 | 1.21 | 0.24% | 1.42% | 11.3% |
| 5 | 0.03 | 1.02 | 0.05% | 1.33% | 10.5% |
| 10 | -0.19 | 0.76 | -0.32% | 1.33% | 10.5% |
| 20 | -0.31 | 0.56 | -0.54% | 1.28% | 10.1% |
| 40 | -0.22 | 0.49 | -0.43% | 1.14% | 9.0% |
| 60 | -0.14 | 0.47 | -0.29% | 1.03% | 8.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.18 | 0.14 | 0.09 | 0.05 | 0.08 | 0.07 | 0.05 | 0.05 | 0.03 | 0.00 | 0.02 | -0.00 | 0.01 | -0.02 | -0.04 | -0.06 | -0.07 | -0.08 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 2.03 | 0.45 | 2.03 | 0.45 | 2.00 | 0.79 |
| 2013 | 0.38 | 4.05 | 2.44 | 4.05 | 2.44 | 3.45 | 2.22 |
| 2014 | 0.07 | 1.50 | -0.24 | 1.50 | -0.24 | 1.37 | 0.04 |
| 2015 | -0.21 | -0.12 | -1.44 | -0.12 | -1.44 | -0.61 | -1.65 |
| 2016 | 0.14 | 0.28 | -1.01 | 0.28 | -1.01 | 0.67 | -0.38 |
| 2017 | 0.21 | 1.19 | -0.38 | 1.19 | -0.38 | 0.98 | -0.26 |
| 2018 | -0.10 | 0.17 | -1.21 | 0.17 | -1.21 | 0.52 | -0.56 |
| 2019 | 0.24 | 0.97 | -0.56 | 0.97 | -0.56 | 0.91 | -0.25 |
| 2020 | 0.57 | 1.84 | 0.95 | 1.84 | 0.95 | 1.93 | 1.23 |
| 2021 | 0.17 | 1.69 | 0.17 | 1.69 | 0.17 | 1.20 | 0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.29

- Top 1% of name-days: 6% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.32 (return a year 2.07% against 2.05%).
- Against the market: long side 0.94% a year (Sharpe 0.24), short side 1.13% (Sharpe 0.30; positive = its names lagged the market); long share 45%. Raw: long 8.80%, short -6.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.19% | 1.08 | 0.32 |
| mid | 12% | 0.25% | 0.23 | 0.29 |
| high | 30% | 0.61% | 0.61 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRGP@2010-12-07 | TRGP | 0.136% | 6.6% | 1893 |
| IHP@2004-01-02 | DIN | -0.100% | -4.9% | 1899 |
| MW@2004-01-02 | TLRD | -0.098% | -4.8% | 956 |
| CHKR@2011-11-11 | CHKR | 0.095% | 4.7% | 669 |
| CODI@2006-05-11 | CODI | 0.092% | 4.5% | 2411 |
| PER@2011-08-11 | PER | 0.091% | 4.4% | 796 |
| SSW@2005-08-09 | ATCO | 0.089% | 4.3% | 2517 |
| WMB@2004-01-02 | WMB | -0.088% | -4.3% | 2495 |
| SFL@2004-06-17 | SFL | 0.087% | 4.2% | 2517 |
| PLCE@2004-01-02 | PLCE | -0.083% | -4.0% | 274 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00518 | 85.2% | 0.4414% | 2.2% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00579 | -58.4% | -0.3384% | -1.7% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.00757 | -44.2% | -0.3347% | -1.6% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00626 | 50.4% | 0.3156% | 1.5% |  |
| 2020-03-18 | TRGP@2010-12-07 | TRGP | 0.00907 | -34.4% | -0.3121% | -1.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00367 | 83.0% | -0.3044% | -1.5% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00506 | -59.5% | 0.3014% | 1.5% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | -0.00509 | 57.4% | -0.2922% | -1.4% |  |
| 2020-03-16 | APA@2004-01-02 | APA | 0.00901 | -32.3% | -0.2915% | -1.4% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00604 | 48.1% | 0.2910% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.03 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **59,460**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
