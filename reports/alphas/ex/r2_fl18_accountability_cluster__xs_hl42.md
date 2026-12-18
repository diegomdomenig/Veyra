# r2_fl18_accountability_cluster__xs_hl42

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; only when the firm's 5.02 count in the 63 sessions to t0 beats its own habit (the 504 sessions before, scaled) by at least 1; half-life 42 sessions, cut at 168.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.73 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -77% / 44% / -35% |
| rank IC (1 session ahead), mean | -0.0042 |
| IC information ratio, annualised | -0.64 |
| IC t-stat (Newey-West, 10 lags) | -2.05 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0082 / -2.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.45 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.56 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 2.20% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.53% / 3.41% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.56 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.77 | 0.56 |
| residual Sharpe after momentum and reversal | 0.73 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.55 |
| rank IC x 100 | -0.42 | 0.06 |
| IC t-stat | -2.05 | 0.42 |
| P&L t-stat, gross, unsmoothed | 2.45 | 1.64 |
| Sharpe, gross, best-net half-life | 0.76 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 | 0.44 |
| best-net half-life | 2 | 2 |
| style R² | 0.08 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **0.73** | 0.16 | -0.02 | 0.04 |
| unsmoothed (h0) | 0.77 | 0.73 | 0.16 | -0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.13 | -0.10 | 0.07 | -0.02 | -0.14 | 0.14 | 0.03 | 0.04 | 0.18 | -0.10 | -0.07 | -0.00 | -0.01 | 0.05 | 0.08 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.56 | 0.77 | 2.16% | 0.58% | 4.6% |
| 2 | 0.57 | 0.76 | 2.20% | 0.47% | 3.7% |
| 5 | 0.52 | 0.70 | 1.99% | 0.43% | 3.4% |
| 10 | 0.44 | 0.62 | 1.65% | 0.41% | 3.2% |
| 20 | 0.33 | 0.50 | 1.18% | 0.38% | 3.1% |
| 40 | 0.18 | 0.36 | 0.61% | 0.36% | 2.9% |
| 60 | 0.08 | 0.27 | 0.27% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.42 | -0.41 | -0.42 | -0.45 | -0.44 | -0.43 | -0.43 | -0.42 | -0.42 | -0.41 | -0.41 | -0.38 | -0.39 | -0.39 | -0.40 | -0.39 | -0.38 | -0.42 | -0.42 | -0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.81 | 0.43 | 0.14 | 0.43 | 0.14 | 0.40 | 0.15 |
| 2013 | -0.20 | 0.84 | 0.51 | 0.84 | 0.51 | 0.87 | 0.58 |
| 2014 | -1.13 | 0.97 | 0.64 | 0.97 | 0.64 | 1.04 | 0.76 |
| 2015 | -0.85 | 0.67 | 0.44 | 0.67 | 0.44 | 0.66 | 0.45 |
| 2016 | 0.41 | 0.25 | 0.04 | 0.25 | 0.04 | 0.26 | 0.07 |
| 2017 | -0.32 | 1.76 | 1.51 | 1.76 | 1.51 | 1.62 | 1.40 |
| 2018 | 0.89 | 2.18 | 2.00 | 2.18 | 2.00 | 2.31 | 2.14 |
| 2019 | -0.05 | -0.76 | -1.02 | -0.76 | -1.02 | -0.75 | -0.98 |
| 2020 | -0.14 | 0.94 | 0.77 | 0.94 | 0.77 | 0.75 | 0.60 |
| 2021 | -1.99 | 0.52 | 0.36 | 0.52 | 0.36 | 0.58 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: -77% of the gross P&L (44% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 2.70% against 2.99%).
- Against the market: long side -0.42% a year (Sharpe -0.21), short side 3.37% (Sharpe 0.75; positive = its names lagged the market); long share -14%. Raw: long 7.46%, short -4.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 2.71% | 1.06 | 0.38 |
| mid | 15% | 0.46% | 0.19 | 0.33 |
| high | -6% | -0.18% | -0.08 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.402% | -13.4% | 547 |
| MARA@2014-07-28 | MARA | -0.388% | -13.0% | 251 |
| APPY@2007-08-28 | RIOT | 0.380% | 12.7% | 439 |
| PUMP@2017-03-17 | PUMP | 0.267% | 8.9% | 525 |
| DY@2004-01-02 | DY | -0.244% | -8.2% | 2517 |
| CAKE@2004-01-02 | CAKE | -0.235% | -7.9% | 2517 |
| FD@2004-01-02 | M | -0.218% | -7.3% | 2496 |
| NVAX@2004-01-02 | NVAX | -0.208% | -7.0% | 985 |
| GVA@2004-01-02 | GVA | -0.191% | -6.4% | 2517 |
| ACET@2004-01-02 | ACET | 0.189% | 6.3% | 585 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.02171 | 64.9% | -1.4081% | -4.7% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.02179 | -64.1% | 1.3957% | 4.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.01215 | 85.8% | -1.0424% | -3.5% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.02460 | 39.7% | -0.9774% | -3.3% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.02336 | -41.8% | 0.9756% | 3.3% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.02308 | -41.2% | 0.9498% | 3.2% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.02135 | 42.4% | -0.9054% | -3.0% |  |
| 2018-07-02 | MDXG@2013-04-25 | MDXG | -0.02240 | -38.5% | 0.8623% | 2.9% |  |
| 2018-02-16 | APPY@2007-08-28 | RIOT | -0.02467 | -33.4% | 0.8234% | 2.8% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.01772 | 45.2% | -0.8010% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | -0.35 | -0.52 |

## Trials

Trials in this window, every evaluation counted: **14,394**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
