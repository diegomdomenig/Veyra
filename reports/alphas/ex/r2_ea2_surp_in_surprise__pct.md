# r2_ea2_surp_in_surprise__pct

EA2 as a rank in the firm's own history: where the surprise falls among the previous 8 surprises (at least 4), from -1 to 1; linear decay over 42 sessions.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.08** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.09 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.00 / 0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -572% / 14% / 346% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.49 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 10% |
| event IC (scored names only), mean / t-stat | 0.0025 / 2.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.95 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.29 |
| Sharpe, net, traded one session later | -0.95 |
| Sharpe, net of the cost model ($100M) | -1.41 |
| annual return, net of 5 bps | -1.21% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / -0.73% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | 0.11 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.08 | 0.11 |
| residual Sharpe after momentum and reversal | 0.09 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.00 | 0.05 |
| rank IC x 100 | 0.15 | 0.15 |
| IC t-stat | 2.49 | 2.26 |
| P&L t-stat, gross, unsmoothed | 0.22 | 0.31 |
| Sharpe, gross, best-net half-life | -0.51 | -0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.95 | -0.74 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.08 | **0.09** | 0.03 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.08 | 0.09 | 0.03 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | -0.06 | -0.04 | -0.01 | -0.04 | 0.15 | 0.09 | -0.18 | 0.12 | -0.01 | -0.03 | 0.05 | 0.06 | 0.01 | 0.12 | -0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.29 | 0.08 | -1.73% | 1.63% | 12.9% |
| 2 | -1.30 | -0.26 | -1.61% | 1.07% | 8.5% |
| 5 | -1.36 | -0.53 | -1.57% | 0.75% | 5.9% |
| 10 | -1.33 | -0.65 | -1.49% | 0.55% | 4.3% |
| 20 | -1.17 | -0.61 | -1.35% | 0.43% | 3.4% |
| 40 | -1.00 | -0.52 | -1.22% | 0.37% | 2.9% |
| 60 | -0.95 | -0.51 | -1.21% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.10 | 0.09 | 0.07 | 0.05 | 0.08 | 0.09 | 0.08 | 0.05 | 0.04 | 0.04 | 0.04 | 0.02 | -0.01 | -0.01 | -0.04 | -0.06 | -0.07 | -0.06 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.01 | 0.76 | -0.17 | 0.76 | -0.17 | -0.77 | -1.12 |
| 2014 | 0.14 | 0.03 | -1.86 | 0.03 | -1.86 | 0.27 | -0.35 |
| 2015 | 0.38 | 1.50 | -0.11 | 1.50 | -0.11 | -0.78 | -1.36 |
| 2016 | 0.39 | 0.66 | -0.93 | 0.66 | -0.93 | -0.84 | -1.40 |
| 2017 | 0.38 | 1.31 | -0.50 | 1.31 | -0.50 | -0.93 | -1.51 |
| 2018 | -0.01 | -1.09 | -2.68 | -1.09 | -2.68 | -1.79 | -2.30 |
| 2019 | -0.42 | -2.07 | -3.72 | -2.07 | -3.72 | -1.75 | -2.27 |
| 2020 | 0.00 | -1.73 | -2.93 | -1.73 | -2.93 | -0.16 | -0.55 |
| 2021 | 0.40 | 1.84 | 0.54 | 1.84 | 0.54 | 1.03 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.08

- Top 1% of name-days: -572% of the gross P&L (14% of the absolute contributions); top 10 names: 346%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.00% against 0.11%).
- Against the market: long side 0.87% a year (Sharpe 0.64), short side -0.77% (Sharpe -0.55; positive = its names lagged the market); long share 844%. Raw: long 7.17%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -265% | -0.29% | -0.34 | 0.27 |
| mid | -111% | -0.12% | -0.13 | 0.28 |
| high | 476% | 0.53% | 0.62 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.186% | 168.0% | 1255 |
| NAV@2004-01-02 |  | 0.076% | 68.7% | 1382 |
| SIG@2004-11-16 | SIG | 0.060% | 53.9% | 1361 |
| ZUMZ@2005-05-06 | ZUMZ | 0.058% | 52.3% | 1321 |
| THO@2004-01-02 | THO | 0.054% | 49.1% | 1442 |
| BKS@2004-01-02 | BKS | -0.053% | -47.5% | 837 |
| HOME@2016-08-04 |  | 0.048% | 43.7% | 447 |
| DBRN@2004-01-02 | ASNA | 0.048% | 43.5% | 527 |
| OLLI@2015-07-16 | OLLI | -0.048% | -43.1% | 859 |
| BLI@2004-01-02 | BIG | -0.047% | -42.5% | 1363 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.07684 | -11.2% | 0.8604% | 77.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00369 | 134.8% | 0.4974% | 44.9% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | 0.07699 | 5.6% | 0.4309% | 38.9% |  |
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.04912 | -8.6% | -0.4208% | -38.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00424 | 92.7% | 0.3929% | 35.5% |  |
| 2013-07-01 | BKS@2004-01-02 | BKS | -0.04373 | 9.0% | -0.3918% | -35.4% |  |
| 2013-06-11 | MFRM@2011-11-18 | MFRM | -0.06638 | -5.4% | 0.3590% | 32.4% |  |
| 2013-06-25 | NAV@2004-01-02 | NAV | -0.07125 | 5.0% | -0.3533% | -31.9% |  |
| 2021-01-13 | GME@2004-01-02 | GME | 0.00588 | 57.4% | 0.3374% | 30.5% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.04827 | 5.7% | 0.2748% | 24.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.18 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **21,450**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
