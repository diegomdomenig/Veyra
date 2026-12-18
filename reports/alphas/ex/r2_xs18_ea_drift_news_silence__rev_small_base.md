# r2_xs18_ea_drift_news_silence__rev_small_base

revenue_sue only, small half only, no multiplier.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.32 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.63 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 18% / 1% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.58 |
| IC t-stat (Newey-West, 10 lags) | 4.57 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 3.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 1.18% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.98% / -0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.48 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.19 | 0.31 |
| residual Sharpe after momentum and reversal | 0.32 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.54 |
| rank IC x 100 | 0.30 | 0.37 |
| IC t-stat | 4.57 | 4.98 |
| P&L t-stat, gross, unsmoothed | 0.55 | 0.95 |
| Sharpe, gross, best-net half-life | 0.48 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.53 | **0.32** | 0.54 | 0.06 | 0.44 |
| unsmoothed (h0) | 0.19 | -0.10 | 0.51 | 0.11 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.12 | 0.21 | 0.02 | -0.03 | 0.12 | 0.58 | -0.09 | 0.44 | 0.07 | -0.39 | -0.36 | -0.26 | -0.28 | 0.56 | 0.62 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.19 | -1.82% | 2.39% | 19.0% |
| 2 | -0.16 | 0.26 | -0.66% | 1.51% | 12.0% |
| 5 | 0.12 | 0.45 | 0.49% | 1.03% | 8.2% |
| 10 | 0.28 | 0.53 | 1.05% | 0.70% | 5.5% |
| 20 | 0.30 | 0.50 | 1.12% | 0.50% | 4.0% |
| 40 | 0.30 | 0.48 | 1.13% | 0.41% | 3.2% |
| 60 | 0.32 | 0.48 | 1.18% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.32 | 0.29 | 0.33 | 0.33 | 0.30 | 0.31 | 0.30 | 0.30 | 0.29 | 0.30 | 0.31 | 0.33 | 0.30 | 0.30 | 0.28 | 0.30 | 0.28 | 0.29 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | -0.35 | -0.73 | -0.98 | -1.97 | -0.67 | -0.93 |
| 2013 | 0.03 | -0.87 | -1.37 | -1.56 | -2.61 | -0.18 | -0.51 |
| 2014 | 0.27 | 1.70 | 1.24 | 1.69 | 0.58 | 1.72 | 1.45 |
| 2015 | 0.41 | 1.26 | 0.97 | 0.36 | -0.39 | 1.07 | 0.87 |
| 2016 | -0.05 | -1.44 | -1.70 | -1.67 | -2.29 | -1.58 | -1.75 |
| 2017 | 0.46 | 2.44 | 2.11 | 2.81 | 1.97 | 2.41 | 2.21 |
| 2018 | 0.52 | 2.07 | 1.69 | 1.71 | 0.83 | 1.43 | 1.21 |
| 2019 | 0.37 | -0.06 | -0.38 | -0.19 | -0.89 | 0.07 | -0.15 |
| 2020 | 0.41 | 1.11 | 0.97 | 0.87 | 0.52 | 1.12 | 1.01 |
| 2021 | 0.50 | -0.12 | -0.32 | -0.56 | -0.95 | -0.22 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.53

- Top 1% of name-days: -13% of the gross P&L (18% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 2.28% against 1.99%).
- Against the market: long side 2.03% a year (Sharpe 0.69), short side -0.05% (Sharpe -0.02; positive = its names lagged the market); long share 103%. Raw: long 9.89%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 1.39% | 0.72 | 0.57 |
| mid | 56% | 1.12% | 0.52 | 0.39 |
| high | -26% | -0.51% | -0.47 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.181% | -9.1% | 970 |
| SGMS@2004-01-02 | SGMS | -0.127% | -6.3% | 2517 |
| QLYS@2012-09-28 | QLYS | 0.089% | 4.4% | 1734 |
| EDIT@2016-02-03 | EDIT | 0.087% | 4.3% | 667 |
| APPY@2007-08-28 | RIOT | -0.086% | -4.3% | 226 |
| SPSC@2010-04-22 | SPSC | 0.085% | 4.3% | 1486 |
| STRP@2013-08-01 |  | -0.081% | -4.1% | 556 |
| TRUP@2014-07-18 | TRUP | 0.078% | 3.9% | 922 |
| EXPI@2018-05-21 | EXPI | 0.077% | 3.9% | 286 |
| KMRT@2004-01-02 | SHLD | 0.075% | 3.7% | 574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00813 | 134.8% | -1.0957% | -5.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00787 | 92.7% | -0.7293% | -3.7% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | -0.01154 | 52.1% | -0.6018% | -3.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00851 | 67.9% | -0.5773% | -2.9% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00899 | -60.0% | 0.5396% | 2.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00583 | 85.3% | 0.4973% | 2.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00362 | 103.9% | -0.3762% | -1.9% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.00842 | -44.3% | 0.3731% | 1.9% |  |
| 2021-02-04 | GME@2004-01-02 | GME | -0.00878 | -42.1% | 0.3695% | 1.9% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00723 | 51.1% | -0.3695% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: -245% of the gross P&L (18% of the absolute contributions); top 10 names: -133%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.27% against 0.82%).
- Against the market: long side 1.78% a year (Sharpe 0.54), short side -0.98% (Sharpe -0.26; positive = its names lagged the market); long share 222%. Raw: long 9.64%, short -8.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 165% | 1.36% | 0.58 | 0.58 |
| mid | 56% | 0.46% | 0.18 | 0.38 |
| high | -121% | -0.99% | -0.56 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.565% | -68.5% | 511 |
| PRGS@2004-01-02 | PRGS | -0.250% | -30.3% | 1600 |
| DOMO@2018-06-29 | DOMO | 0.157% | 19.1% | 377 |
| BBBY@2004-01-02 | BBBY | -0.144% | -17.5% | 387 |
| STRP@2013-08-01 | STRP | -0.138% | -16.7% | 318 |
| APOL@2004-01-02 |  | -0.136% | -16.5% | 472 |
| KFY@2004-01-02 | KFY | -0.121% | -14.7% | 1601 |
| APPY@2007-08-28 | RIOT | -0.108% | -13.1% | 154 |
| EDIT@2016-02-03 | EDIT | 0.106% | 12.8% | 435 |
| CMN@2004-01-02 | CMD | 0.105% | 12.7% | 720 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.01876 | 134.8% | -2.5294% | -30.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01978 | 92.7% | -1.8338% | -22.3% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.02255 | 51.1% | -1.1516% | -14.0% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | -0.01859 | 52.1% | -0.9691% | -11.8% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.02123 | -44.3% | 0.9401% | 11.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01242 | 67.9% | -0.8429% | -10.2% |  |
| 2019-10-10 | BBBY@2004-01-02 | BBBY | -0.03771 | 21.6% | -0.8137% | -9.9% |  |
| 2019-01-16 | UNFI@2004-01-02 | UNFI | 0.02831 | 28.3% | 0.8009% | 9.7% |  |
| 2012-01-24 | PRGS@2004-01-02 | PRGS | -0.14974 | 5.2% | -0.7843% | -9.5% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.01235 | -60.0% | 0.7407% | 9.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.32 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **28,464**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
