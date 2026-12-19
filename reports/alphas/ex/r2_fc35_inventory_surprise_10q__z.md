# r2_fc35_inventory_surprise_10q__z

The main, winsorised z-score instead of rank.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -52% / 17% / -53% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 3.17 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / -0.31% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.53 |
| residual Sharpe after momentum and reversal | 0.35 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.59 |
| rank IC x 100 | 0.13 | 0.12 |
| IC t-stat | 3.17 | 2.66 |
| P&L t-stat, gross, unsmoothed | 1.35 | 1.77 |
| Sharpe, gross, best-net half-life | 0.24 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | 0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.08 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.35** | 0.08 | -0.00 | 0.03 |
| unsmoothed (h0) | 0.40 | 0.35 | 0.08 | -0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.07 | 0.01 | -0.02 | 0.01 | -0.06 | 0.18 | -0.03 | -0.02 | 0.11 | -0.08 | -0.08 | -0.03 | -0.01 | 0.15 | 0.08 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 0.40 | -1.30% | 2.00% | 15.8% |
| 2 | -0.50 | 0.21 | -1.10% | 1.31% | 10.4% |
| 5 | -0.34 | 0.25 | -0.70% | 0.96% | 7.6% |
| 10 | -0.19 | 0.27 | -0.37% | 0.65% | 5.2% |
| 20 | -0.14 | 0.24 | -0.26% | 0.46% | 3.7% |
| 40 | -0.16 | 0.16 | -0.30% | 0.37% | 2.9% |
| 60 | -0.18 | 0.12 | -0.35% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.09 | 0.07 | 0.07 | 0.07 | 0.08 | 0.07 | 0.09 | 0.10 | 0.08 | 0.07 | 0.02 | 0.05 | 0.05 | 0.05 | 0.07 | 0.04 | 0.03 | 0.03 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 1.10 | 0.34 | 1.10 | 0.34 | -0.12 | -0.42 |
| 2013 | -0.07 | -0.70 | -1.80 | -0.70 | -1.80 | 0.20 | -0.25 |
| 2014 | 0.44 | 2.20 | 1.09 | 2.20 | 1.09 | 1.55 | 1.15 |
| 2015 | -0.01 | 1.26 | 0.23 | 1.26 | 0.23 | 1.01 | 0.57 |
| 2016 | 0.30 | 1.43 | 0.31 | 1.43 | 0.31 | 1.31 | 0.85 |
| 2017 | 0.18 | 0.06 | -1.12 | 0.06 | -1.12 | -1.13 | -1.64 |
| 2018 | 0.15 | 1.00 | -0.04 | 1.00 | -0.04 | 0.88 | 0.48 |
| 2019 | -0.14 | -1.07 | -1.98 | -1.07 | -1.98 | -0.28 | -0.64 |
| 2020 | -0.03 | -0.88 | -1.62 | -0.88 | -1.62 | -1.11 | -1.40 |
| 2021 | 0.44 | 0.54 | -0.35 | 0.54 | -0.35 | 0.81 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: -52% of the gross P&L (17% of the absolute contributions); top 10 names: -53%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.20% against 0.94%).
- Against the market: long side 0.58% a year (Sharpe 0.21), short side 0.36% (Sharpe 0.13; positive = its names lagged the market); long share 62%. Raw: long 8.10%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 115% | 1.08% | 0.73 | 0.29 |
| mid | 7% | 0.06% | 0.05 | 0.29 |
| high | -22% | -0.21% | -0.13 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.295% | -31.5% | 1397 |
| KSS@2004-01-02 | KSS | -0.179% | -19.1% | 1174 |
| MU@2004-01-02 | MU | -0.155% | -16.5% | 1318 |
| CONN@2004-01-02 | CONN | 0.155% | 16.5% | 960 |
| PLCE@2004-01-02 | PLCE | -0.147% | -15.7% | 1453 |
| HIBB@2004-01-02 | HIBB | 0.147% | 15.6% | 1413 |
| A@2004-01-02 | A | -0.133% | -14.2% | 1542 |
| FSLR@2006-11-17 | FSLR | 0.120% | 12.7% | 1277 |
| SIG@2004-11-16 | SIG | -0.116% | -12.4% | 1458 |
| BLI@2004-01-02 | BIG | 0.106% | 11.3% | 1410 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.01462 | 134.8% | -1.9711% | -21.0% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.03006 | 43.4% | 1.3061% | 13.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01323 | 92.7% | -1.2267% | -13.1% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | 0.03025 | -36.4% | -1.1010% | -11.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01051 | 67.9% | -0.7135% | -7.6% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.01474 | -44.3% | 0.6530% | 7.0% |  |
| 2012-07-05 | KSS@2004-01-02 | KSS | -0.09515 | 6.3% | -0.5955% | -6.3% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.01165 | 51.1% | -0.5948% | -6.3% |  |
| 2021-01-26 | BBBY@2004-01-02 | BBBY | 0.02771 | 20.2% | 0.5591% | 6.0% |  |
| 2012-04-25 | JCP@2004-01-02 | JCP | 0.09249 | 5.5% | 0.5061% | 5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.14 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **85,066**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
