# r2_pm64_dividend_month_premium__hiyld_payers

Top-third yield regular payers only, in the window against the other top-third payers (everyone else out of the book).

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.05 / 1.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.07 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 13% / 28% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 1.00 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 3.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.11 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -2.13 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 13.1% |
| cost-model cost a year | 4.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.56% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 1.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 1.06 |
| residual Sharpe after momentum and reversal | 1.05 | 1.18 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 1.11 |
| rank IC x 100 | 0.08 | 0.11 |
| IC t-stat | 1.00 | 1.26 |
| P&L t-stat, gross, unsmoothed | 3.11 | 3.20 |
| Sharpe, gross, best-net half-life | 0.84 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.21 |
| best-net half-life | 2 | 2 |
| style R² | 0.01 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.05 | **1.05** | 0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | 1.05 | 1.05 | 0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | -0.01 | 0.02 | -0.03 | 0.01 | 0.05 | 0.03 | 0.00 | 0.02 | 0.04 | -0.03 | 0.03 | -0.02 | 0.01 | 0.01 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 1.05 | -0.72% | 2.26% | 17.9% |
| 2 | -0.30 | 0.84 | -0.50% | 1.65% | 13.1% |
| 5 | -0.55 | 0.51 | -0.91% | 1.50% | 11.9% |
| 10 | -0.83 | 0.18 | -1.38% | 1.43% | 11.3% |
| 20 | -0.95 | -0.03 | -1.62% | 1.32% | 10.5% |
| 40 | -0.75 | 0.03 | -1.37% | 1.16% | 9.2% |
| 60 | -0.60 | 0.07 | -1.16% | 1.04% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.04 | -0.02 | -0.03 | -0.06 | -0.09 | -0.07 | -0.10 | -0.08 | -0.10 | -0.11 | -0.10 | -0.08 | -0.09 | -0.09 | -0.10 | -0.15 | -0.14 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 3.95 | 2.22 | 3.95 | 2.22 | 3.55 | 2.25 |
| 2013 | 0.25 | 3.16 | 1.48 | 3.16 | 1.48 | 2.50 | 1.24 |
| 2014 | -0.26 | 1.86 | -0.05 | 1.86 | -0.05 | 1.27 | -0.13 |
| 2015 | -0.32 | -0.96 | -2.49 | -0.96 | -2.49 | -1.50 | -2.77 |
| 2016 | -0.10 | -0.40 | -1.77 | -0.40 | -1.77 | -0.38 | -1.42 |
| 2017 | 0.13 | -0.15 | -1.91 | -0.15 | -1.91 | 0.29 | -1.07 |
| 2018 | -0.16 | 0.01 | -1.51 | 0.01 | -1.51 | 0.23 | -0.96 |
| 2019 | 0.41 | 1.16 | -0.38 | 1.16 | -0.38 | 0.96 | -0.20 |
| 2020 | 0.66 | 1.65 | 0.71 | 1.65 | 0.71 | 1.55 | 0.79 |
| 2021 | -0.13 | 0.86 | -0.90 | 0.86 | -0.90 | 0.04 | -1.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.05

- Top 1% of name-days: 45% of the gross P&L (13% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 1.81% against 1.78%).
- Against the market: long side 1.09% a year (Sharpe 0.27), short side 0.71% (Sharpe 0.18; positive = its names lagged the market); long share 61%. Raw: long 8.95%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 1.00% | 0.83 | 0.32 |
| mid | 1% | 0.02% | 0.02 | 0.29 |
| high | 43% | 0.76% | 0.72 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IHP@2004-01-02 | DIN | -0.170% | -9.5% | 1899 |
| TRGP@2010-12-07 | TRGP | 0.170% | 9.5% | 1893 |
| CODI@2006-05-11 | CODI | 0.164% | 9.2% | 2411 |
| SSW@2005-08-09 | ATCO | 0.160% | 9.0% | 2517 |
| SFL@2004-06-17 | SFL | 0.108% | 6.1% | 2517 |
| PLCE@2004-01-02 | PLCE | -0.101% | -5.6% | 274 |
| CVI@2007-10-23 | CVI | -0.099% | -5.6% | 1697 |
| OKE@2004-01-02 | OKE | 0.099% | 5.5% | 2240 |
| UNM@2004-01-02 | UNM | 0.087% | 4.9% | 864 |
| EV@2004-01-02 | EV | 0.087% | 4.9% | 1060 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00805 | 85.2% | 0.6857% | 3.9% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00906 | -58.4% | -0.5293% | -3.0% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.01141 | -44.2% | -0.5044% | -2.8% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00977 | 48.1% | 0.4705% | 2.6% |  |
| 2020-03-18 | IBOC@2004-01-02 | IBOC | 0.01219 | -32.8% | -0.4003% | -2.2% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | -0.00660 | 57.4% | -0.3787% | -2.1% |  |
| 2020-03-24 | APA@2004-01-02 | APA | 0.01273 | 29.5% | 0.3752% | 2.1% |  |
| 2020-03-18 | XHR@2015-02-04 | XHR | 0.01024 | -33.9% | -0.3469% | -1.9% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00662 | -50.5% | -0.3340% | -1.9% |  |
| 2020-03-24 | DSW@2005-06-29 | DBI | 0.00996 | 33.5% | 0.3340% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.08 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **58,424**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
