# r2_ea2_surp_in_surprise__large_hold5

EA2 main score on the more liquid half (as __large), held 5 sessions.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 22% / -17% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 1.75 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0055 / 1.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.58 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -1.14 |
| Sharpe, net of the cost model ($100M) | -4.55 |
| annual return, net of 5 bps | -2.03% |
| daily turnover | 42.1% |
| cost-model cost a year | 25.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.81% / -0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 66% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.33.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.34 |
| residual Sharpe after momentum and reversal | 0.81 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.35 |
| rank IC x 100 | 0.10 | 0.19 |
| IC t-stat | 1.75 | 3.63 |
| P&L t-stat, gross, unsmoothed | 2.58 | 1.10 |
| Sharpe, gross, best-net half-life | 0.80 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.45 |
| best-net half-life | 0 | 2 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.80 | **0.81** | -0.04 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.80 | 0.81 | -0.04 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.05 | -0.03 | 0.06 | 0.01 | -0.06 | -0.01 | -0.10 | 0.01 | -0.00 | 0.02 | 0.04 | 0.00 | -0.05 | 0.02 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 0.80 | -2.03% | 5.30% | 42.1% |
| 2 | -0.61 | 0.30 | -2.09% | 2.92% | 23.2% |
| 5 | -1.05 | -0.07 | -2.16% | 1.81% | 14.4% |
| 10 | -0.68 | 0.16 | -1.12% | 1.15% | 9.1% |
| 20 | -0.68 | -0.05 | -0.99% | 0.68% | 5.4% |
| 40 | -0.57 | -0.06 | -0.82% | 0.50% | 4.0% |
| 60 | -0.54 | -0.08 | -0.80% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.14 | 0.15 | 0.14 | 0.07 | 0.00 | 0.05 | 0.04 | 0.03 | 0.02 | -0.02 | 0.01 | 0.06 | 0.01 | 0.02 | -0.00 | 0.05 | 0.03 | 0.02 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 0.48 | -0.70 | 0.48 | -0.70 | 0.48 | -0.70 |
| 2013 | 0.07 | 0.68 | -0.94 | 0.68 | -0.94 | 0.68 | -0.94 |
| 2014 | 0.02 | 1.52 | -0.19 | 1.52 | -0.19 | 1.52 | -0.19 |
| 2015 | -0.11 | 0.08 | -1.81 | 0.08 | -1.81 | 0.08 | -1.81 |
| 2016 | 0.37 | 1.70 | 0.21 | 1.70 | 0.21 | 1.70 | 0.21 |
| 2017 | 0.02 | 0.58 | -1.20 | 0.58 | -1.20 | 0.58 | -1.20 |
| 2018 | 0.18 | 1.97 | 0.51 | 1.97 | 0.51 | 1.97 | 0.51 |
| 2019 | 0.20 | 0.67 | -0.50 | 0.67 | -0.50 | 0.67 | -0.50 |
| 2020 | -0.10 | -0.54 | -1.48 | -0.54 | -1.48 | -0.54 | -1.48 |
| 2021 | 0.31 | 1.62 | 0.60 | 1.62 | 0.60 | 1.62 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.80

- Top 1% of name-days: 71% of the gross P&L (22% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 3.37% against 3.41%).
- Against the market: long side 3.81% a year (Sharpe 0.92), short side -0.39% (Sharpe -0.09; positive = its names lagged the market); long share 112%. Raw: long 7.01%, short -3.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 9% | 0.32% | 0.10 | 0.16 |
| high | 91% | 3.09% | 0.80 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | -0.429% | -12.6% | 20 |
| MDB@2017-10-19 | MDB | 0.355% | 10.4% | 47 |
| VUZI@2015-01-28 | VUZI | 0.342% | 10.0% | 15 |
| ULTA@2007-10-25 | ULTA | -0.307% | -9.0% | 93 |
| GPS@2004-01-02 | GPS | -0.275% | -8.1% | 167 |
| COUP@2016-10-06 | COUP | -0.273% | -8.0% | 48 |
| GME@2004-01-02 | GME | 0.241% | 7.1% | 84 |
| CIEN@2004-01-02 | CIEN | -0.235% | -6.9% | 93 |
| NTAP@2004-01-02 | NTAP | 0.232% | 6.8% | 168 |
| CHWY@2019-06-14 | CHWY | -0.232% | -6.8% | 13 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-17 | BAC@2004-01-02 | BAC | -0.28445 | 8.7% | -2.4700% | -7.3% |  |
| 2020-03-16 | ULTA@2007-10-25 | ULTA | 0.10596 | -22.0% | -2.3295% | -6.8% |  |
| 2020-03-16 | AXSM@2015-11-19 | AXSM | 0.07740 | -29.9% | -2.3128% | -6.8% |  |
| 2020-11-20 | BLNK@2018-02-14 | BLNK | -0.09122 | 23.6% | -2.1536% | -6.3% |  |
| 2021-03-17 | VUZI@2015-01-28 | VUZI | 0.12909 | 16.0% | 2.0651% | 6.1% |  |
| 2020-03-16 | DCPH@2017-09-28 | DCPH | -0.10533 | -19.0% | 2.0056% | 5.9% |  |
| 2020-03-12 | CLDR@2017-04-28 | CLDR | 0.15686 | -10.3% | -1.6104% | -4.7% |  |
| 2020-03-12 | CNQ@2004-01-02 | CNQ | -0.09105 | -16.5% | 1.5033% | 4.4% |  |
| 2020-06-10 | SIG@2004-11-16 | SIG | 0.11219 | -13.3% | -1.4895% | -4.4% |  |
| 2021-05-21 | GMHI@2019-03-25 | LAZR | -0.19108 | -7.6% | 1.4438% | 4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.07 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **22,976**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
