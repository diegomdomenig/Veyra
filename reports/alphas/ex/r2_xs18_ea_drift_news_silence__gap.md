# r2_xs18_ea_drift_news_silence__gap

As main with S - 0.5 x the reaction z over a, a+1 (the part of the surprise the first two days did not price).

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.26 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 112% / 17% / 6% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.53 |
| IC t-stat (Newey-West, 10 lags) | -1.50 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.27 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.90 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / -0.25% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.46 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.42 | 0.45 |
| residual Sharpe after momentum and reversal | 0.26 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.48 |
| rank IC x 100 | -0.09 | -0.05 |
| IC t-stat | -1.50 | -0.73 |
| P&L t-stat, gross, unsmoothed | 1.27 | 1.41 |
| Sharpe, gross, best-net half-life | 0.17 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.27 |
| best-net half-life | 20 | 10 |
| style R² | 0.13 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.42 | **0.26** | 0.00 | 0.10 | 0.05 |
| unsmoothed (h0) | 0.42 | 0.26 | 0.00 | 0.10 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.05 | 0.03 | 0.02 | 0.02 | 0.14 | -0.07 | -0.13 | 0.14 | -0.18 | -0.04 | -0.03 | 0.03 | 0.01 | 0.20 | 0.13 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | 0.42 | -1.57% | 2.05% | 16.3% |
| 2 | -0.57 | 0.41 | -0.93% | 1.34% | 10.6% |
| 5 | -0.44 | 0.36 | -0.65% | 0.93% | 7.4% |
| 10 | -0.40 | 0.25 | -0.56% | 0.66% | 5.2% |
| 20 | -0.37 | 0.17 | -0.53% | 0.51% | 4.0% |
| 40 | -0.41 | 0.06 | -0.59% | 0.42% | 3.4% |
| 60 | -0.45 | -0.01 | -0.66% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.09 | -0.12 | -0.12 | -0.09 | -0.08 | -0.08 | -0.09 | -0.10 | -0.07 | -0.04 | -0.04 | -0.03 | -0.06 | -0.05 | -0.02 | 0.01 | 0.00 | 0.02 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.80 | 0.21 | 1.80 | 0.21 | -0.32 | -0.98 |
| 2013 | -0.31 | -1.18 | -2.94 | -1.18 | -2.94 | -1.09 | -1.77 |
| 2014 | -0.17 | -1.01 | -2.79 | -1.01 | -2.79 | -0.24 | -0.89 |
| 2015 | -0.11 | 0.25 | -1.18 | 0.25 | -1.18 | 1.19 | 0.62 |
| 2016 | -0.22 | -1.28 | -2.67 | -1.28 | -2.67 | -0.69 | -1.21 |
| 2017 | -0.01 | 1.51 | 0.13 | 1.51 | 0.13 | -0.24 | -0.85 |
| 2018 | 0.03 | 1.88 | 0.56 | 1.88 | 0.56 | -0.01 | -0.58 |
| 2019 | -0.14 | -0.49 | -1.97 | -0.49 | -1.97 | 0.89 | 0.26 |
| 2020 | -0.10 | 1.15 | 0.20 | 1.15 | 0.20 | 1.62 | 1.20 |
| 2021 | 0.00 | 0.55 | -0.48 | 0.55 | -0.48 | -0.26 | -0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.42

- Top 1% of name-days: 112% of the gross P&L (17% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.78% against 0.73%).
- Against the market: long side 0.83% a year (Sharpe 0.49), short side -0.09% (Sharpe -0.06; positive = its names lagged the market); long share 113%. Raw: long 8.70%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 0.62% | 0.57 | 0.33 |
| mid | -29% | -0.21% | -0.18 | 0.33 |
| high | 45% | 0.33% | 0.33 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.151% | -20.6% | 1294 |
| RECN@2004-01-02 | RGP | 0.098% | 13.3% | 1480 |
| AZZ@2004-01-02 | AZZ | 0.056% | 7.6% | 1410 |
| STRP@2013-08-01 | STRP | -0.055% | -7.5% | 347 |
| KMX@2004-01-02 | KMX | 0.054% | 7.3% | 1600 |
| KMRT@2004-01-02 | SHLD | -0.053% | -7.2% | 933 |
| PDCO@2004-01-02 | PDCO | -0.052% | -7.1% | 1596 |
| UNFI@2004-01-02 | UNFI | 0.050% | 6.8% | 1502 |
| NX@2008-04-24 | NX | 0.049% | 6.7% | 1562 |
| RHAT@2004-01-02 |  | 0.048% | 6.5% | 1221 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00270 | 151.2% | -0.4077% | -5.6% |  |
| 2017-07-20 | SHLM@2004-01-02 | SHLM | -0.01995 | -16.7% | 0.3336% | 4.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00231 | 134.8% | -0.3108% | -4.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00306 | 92.7% | -0.2833% | -3.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00140 | 172.2% | 0.2406% | 3.3% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.01927 | 12.2% | 0.2359% | 3.2% |  |
| 2020-07-15 | CCL@2004-01-02 | CCL | -0.01452 | 16.2% | -0.2356% | -3.2% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | 0.00421 | 55.5% | 0.2334% | 3.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00203 | 108.0% | -0.2197% | -3.0% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.00781 | 28.1% | -0.2194% | -3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.16 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **27,610**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
