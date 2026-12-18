# r2_ea2_surp_in_surprise__own

EA2 main score only on releases with their own history (at least 4 previous surprises; no fallback); linear decay over 42 sessions.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.04** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.05 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.00 / 0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1286% / 14% / 567% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.10 |
| IC t-stat (Newey-West, 10 lags) | 2.89 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.88 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.25 |
| Sharpe, net, traded one session later | -0.89 |
| Sharpe, net of the cost model ($100M) | -1.34 |
| annual return, net of 5 bps | -1.13% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / -0.77% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.04 | 0.04 |
| residual Sharpe after momentum and reversal | 0.05 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.00 | 0.00 |
| rank IC x 100 | 0.17 | 0.18 |
| IC t-stat | 2.89 | 2.86 |
| P&L t-stat, gross, unsmoothed | 0.12 | 0.10 |
| Sharpe, gross, best-net half-life | -0.45 | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.88 | -0.68 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.04 | **0.05** | 0.04 | -0.02 | 0.02 |
| unsmoothed (h0) | 0.04 | 0.05 | 0.04 | -0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | -0.07 | -0.04 | 0.00 | -0.05 | 0.19 | 0.10 | -0.15 | 0.12 | -0.03 | -0.06 | 0.03 | 0.04 | 0.02 | 0.12 | -0.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.25 | 0.04 | -1.71% | 1.56% | 12.3% |
| 2 | -1.35 | -0.34 | -1.69% | 1.05% | 8.3% |
| 5 | -1.38 | -0.56 | -1.59% | 0.73% | 5.8% |
| 10 | -1.31 | -0.64 | -1.48% | 0.54% | 4.3% |
| 20 | -1.11 | -0.57 | -1.31% | 0.42% | 3.4% |
| 40 | -0.93 | -0.47 | -1.17% | 0.36% | 2.9% |
| 60 | -0.88 | -0.45 | -1.13% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.10 | 0.10 | 0.08 | 0.06 | 0.08 | 0.07 | 0.07 | 0.06 | 0.05 | 0.05 | 0.04 | 0.03 | 0.04 | 0.01 | 0.01 | -0.03 | -0.03 | -0.02 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.02 | 0.55 | -0.34 | 0.55 | -0.34 | -0.90 | -1.26 |
| 2014 | 0.12 | -0.42 | -2.24 | -0.42 | -2.24 | 0.10 | -0.54 |
| 2015 | 0.38 | 1.72 | 0.16 | 1.72 | 0.16 | -0.10 | -0.65 |
| 2016 | 0.38 | 0.29 | -1.19 | 0.29 | -1.19 | -1.54 | -2.06 |
| 2017 | 0.33 | 1.40 | -0.28 | 1.40 | -0.28 | -0.20 | -0.74 |
| 2018 | 0.05 | -1.01 | -2.51 | -1.01 | -2.51 | -1.49 | -2.00 |
| 2019 | -0.35 | -2.03 | -3.61 | -2.03 | -3.61 | -1.96 | -2.48 |
| 2020 | 0.07 | -1.51 | -2.61 | -1.51 | -2.61 | -0.11 | -0.48 |
| 2021 | 0.46 | 1.69 | 0.45 | 1.69 | 0.45 | 1.12 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.04

- Top 1% of name-days: -1286% of the gross P&L (14% of the absolute contributions); top 10 names: 567%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.00% against 0.06%).
- Against the market: long side 0.83% a year (Sharpe 0.62), short side -0.78% (Sharpe -0.55; positive = its names lagged the market); long share 1645%. Raw: long 7.13%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -517% | -0.30% | -0.34 | 0.27 |
| mid | -306% | -0.18% | -0.20 | 0.28 |
| high | 923% | 0.53% | 0.66 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.156% | 270.9% | 1255 |
| ZUMZ@2005-05-06 | ZUMZ | 0.059% | 101.7% | 1321 |
| SIG@2004-11-16 | SIG | 0.058% | 101.2% | 1361 |
| BLI@2004-01-02 | BIG | -0.052% | -90.7% | 1363 |
| LE@2014-04-07 | LE | 0.052% | 90.2% | 984 |
| WDAY@2012-10-12 | WDAY | 0.050% | 87.7% | 1372 |
| DBRN@2004-01-02 | ASNA | 0.048% | 84.2% | 527 |
| THO@2004-01-02 | THO | 0.048% | 83.8% | 1442 |
| OLLI@2015-07-16 | OLLI | -0.047% | -81.9% | 859 |
| PKE@2004-01-02 | PKE | -0.046% | -79.9% | 43 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.06031 | -11.2% | 0.6752% | 117.5% |  |
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.05408 | -8.6% | -0.4633% | -80.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00319 | 134.8% | 0.4303% | 74.9% |  |
| 2013-07-01 | BKS@2004-01-02 | BKS | -0.04271 | 9.0% | -0.3826% | -66.6% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.06337 | 5.7% | 0.3608% | 62.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00359 | 92.7% | 0.3330% | 57.9% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | 0.05826 | 5.6% | 0.3261% | 56.7% |  |
| 2013-06-25 | NAV@2004-01-02 | NAV | -0.05970 | 5.0% | -0.2960% | -51.5% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | 0.00674 | 40.2% | 0.2710% | 47.1% |  |
| 2013-06-11 | VRNT@2004-01-02 | VRNT | -0.14575 | -1.8% | 0.2577% | 44.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.25 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **21,618**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
