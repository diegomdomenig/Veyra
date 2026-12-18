# r2_xs11_uncovered_filing__x502_hold42

As __x502, held flat 42 sessions.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 14% / 31% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.65 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.42 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 9.0% |
| cost-model cost a year | 3.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.22% / 1.37% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.43 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.43 |
| residual Sharpe after momentum and reversal | 0.60 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.43 |
| rank IC x 100 | 0.03 | 0.03 |
| IC t-stat | 0.65 | 0.60 |
| P&L t-stat, gross, unsmoothed | 1.42 | 1.24 |
| Sharpe, gross, best-net half-life | 0.39 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.03 |
| best-net half-life | 2 | 2 |
| style R² | 0.06 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.60** | 0.06 | -0.15 | 0.04 |
| unsmoothed (h0) | 0.48 | 0.60 | 0.06 | -0.15 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.11 | -0.03 | 0.09 | -0.05 | -0.10 | 0.07 | 0.15 | 0.00 | 0.11 | -0.04 | -0.06 | -0.04 | -0.06 | 0.02 | 0.06 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.48 | -0.39% | 1.60% | 12.7% |
| 2 | -0.09 | 0.39 | -0.25% | 1.14% | 9.0% |
| 5 | -0.12 | 0.31 | -0.33% | 0.94% | 7.4% |
| 10 | -0.17 | 0.24 | -0.43% | 0.77% | 6.1% |
| 20 | -0.24 | 0.15 | -0.53% | 0.61% | 4.8% |
| 40 | -0.33 | 0.04 | -0.63% | 0.47% | 3.7% |
| 60 | -0.31 | 0.05 | -0.57% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.03 | 0.03 | 0.01 | 0.00 | 0.02 | 0.00 | 0.02 | 0.02 | 0.02 | 0.01 | 0.03 | 0.03 | 0.05 | 0.04 | 0.02 | 0.02 | 0.05 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.55 | -0.28 | 0.55 | -0.28 | 0.50 | -0.15 |
| 2013 | 0.00 | 0.32 | -0.55 | 0.32 | -0.55 | 0.71 | 0.06 |
| 2014 | -0.18 | -0.54 | -1.23 | -0.54 | -1.23 | -0.08 | -0.62 |
| 2015 | 0.09 | 1.68 | 0.98 | 1.68 | 0.98 | 1.35 | 0.81 |
| 2016 | 0.17 | 2.18 | 1.51 | 2.18 | 1.51 | 1.57 | 1.05 |
| 2017 | 0.04 | -0.49 | -1.09 | -0.49 | -1.09 | -0.42 | -0.92 |
| 2018 | 0.01 | 0.79 | 0.15 | 0.79 | 0.15 | 0.60 | 0.09 |
| 2019 | 0.07 | 1.17 | 0.53 | 1.17 | 0.53 | 0.85 | 0.35 |
| 2020 | 0.12 | 0.80 | 0.40 | 0.80 | 0.40 | 0.50 | 0.19 |
| 2021 | -0.09 | -1.34 | -1.90 | -1.34 | -1.90 | -1.23 | -1.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: 53% of the gross P&L (14% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.40% against 1.46%).
- Against the market: long side -0.05% a year (Sharpe -0.02), short side 1.49% (Sharpe 0.62; positive = its names lagged the market); long share -4%. Raw: long 7.78%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.36% | 0.17 | 0.32 |
| mid | 117% | 1.71% | 0.88 | 0.36 |
| high | -42% | -0.61% | -0.42 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.156% | 10.8% | 408 |
| ZGNX@2010-11-23 | ZGNX | -0.138% | -9.4% | 383 |
| BCEI@2011-12-15 | BCEI | 0.127% | 8.7% | 560 |
| PACB@2010-10-27 | PACB | -0.126% | -8.7% | 92 |
| AT@2010-07-23 | AT | 0.121% | 8.3% | 109 |
| CRC@2014-12-01 | CRC | -0.119% | -8.2% | 345 |
| DYN@2012-10-03 | DYN | 0.112% | 7.7% | 391 |
| THC@2004-01-02 | THC | 0.111% | 7.6% | 920 |
| NVAX@2004-01-02 | NVAX | 0.109% | 7.5% | 181 |
| MIDD@2004-01-02 | MIDD | 0.103% | 7.1% | 378 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00452 | 295.4% | 1.3362% | 9.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00739 | 172.2% | -1.2721% | -8.8% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.01107 | 84.4% | 0.9338% | 6.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.01053 | 87.7% | -0.9238% | -6.4% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.01606 | 55.7% | 0.8942% | 6.2% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.01181 | 75.0% | 0.8850% | 6.1% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | -0.01304 | -55.7% | 0.7263% | 5.0% |  |
| 2021-11-05 | EBS@2006-11-15 | EBS | 0.01831 | -37.1% | -0.6785% | -4.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00233 | 281.1% | 0.6557% | 4.5% |  |
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.01173 | 51.9% | 0.6082% | 4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.17 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **17,782**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
