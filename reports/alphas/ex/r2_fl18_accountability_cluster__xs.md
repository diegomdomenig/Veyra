# r2_fl18_accountability_cluster__xs

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; only when the firm's 5.02 count in the 63 sessions to t0 beats its own habit (the 504 sessions before, scaled) by at least 1; held flat for 126 sessions.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.80 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -38% / 47% / -1% |
| rank IC (1 session ahead), mean | -0.0051 |
| IC information ratio, annualised | -0.77 |
| IC t-stat (Newey-West, 10 lags) | -2.47 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0125 / -2.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.49 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.59 |
| Sharpe, net, traded one session later | 0.61 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 2.64% |
| daily turnover | 4.1% |
| cost-model cost a year | 2.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.97% / 4.34% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.58 |
| residual Sharpe after momentum and reversal | 0.80 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.58 |
| rank IC x 100 | -0.51 | -0.01 |
| IC t-stat | -2.47 | -0.06 |
| P&L t-stat, gross, unsmoothed | 2.49 | 1.70 |
| Sharpe, gross, best-net half-life | 0.78 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 | 0.46 |
| best-net half-life | 2 | 2 |
| style R² | 0.08 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.80 | **0.80** | 0.16 | -0.08 | 0.03 |
| unsmoothed (h0) | 0.80 | 0.80 | 0.16 | -0.08 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.13 | -0.11 | 0.08 | -0.02 | -0.14 | 0.12 | 0.08 | 0.04 | 0.17 | -0.09 | -0.08 | -0.01 | 0.01 | 0.05 | 0.08 | 0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.59 | 0.80 | 2.59% | 0.65% | 5.2% |
| 2 | 0.60 | 0.78 | 2.64% | 0.52% | 4.1% |
| 5 | 0.59 | 0.76 | 2.56% | 0.47% | 3.7% |
| 10 | 0.56 | 0.72 | 2.36% | 0.44% | 3.5% |
| 20 | 0.48 | 0.64 | 1.95% | 0.41% | 3.3% |
| 40 | 0.33 | 0.50 | 1.23% | 0.38% | 3.0% |
| 60 | 0.22 | 0.40 | 0.77% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.51 | -0.52 | -0.54 | -0.56 | -0.56 | -0.54 | -0.53 | -0.51 | -0.50 | -0.49 | -0.50 | -0.50 | -0.53 | -0.52 | -0.55 | -0.52 | -0.52 | -0.52 | -0.54 | -0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.47 | 0.90 | 0.61 | 0.90 | 0.61 | 0.82 | 0.57 |
| 2013 | -0.45 | 1.26 | 0.96 | 1.26 | 0.96 | 1.26 | 0.99 |
| 2014 | -1.25 | 1.02 | 0.70 | 1.02 | 0.70 | 1.15 | 0.88 |
| 2015 | -0.97 | 1.14 | 0.92 | 1.14 | 0.92 | 1.10 | 0.92 |
| 2016 | 0.34 | 0.67 | 0.46 | 0.67 | 0.46 | 0.65 | 0.47 |
| 2017 | -0.28 | 1.32 | 1.07 | 1.32 | 1.07 | 1.19 | 0.98 |
| 2018 | 0.53 | 2.00 | 1.83 | 2.00 | 1.83 | 2.06 | 1.91 |
| 2019 | -0.10 | -0.53 | -0.78 | -0.53 | -0.78 | -0.50 | -0.71 |
| 2020 | -0.27 | 0.72 | 0.56 | 0.72 | 0.56 | 0.54 | 0.39 |
| 2021 | -2.21 | 0.12 | -0.03 | 0.12 | -0.03 | 0.21 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.80

- Top 1% of name-days: -38% of the gross P&L (47% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 3.22% against 3.50%).
- Against the market: long side -0.88% a year (Sharpe -0.42), short side 4.34% (Sharpe 0.86; positive = its names lagged the market); long share -25%. Raw: long 7.00%, short -3.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 2.91% | 0.97 | 0.38 |
| mid | 17% | 0.60% | 0.22 | 0.33 |
| high | -0% | -0.02% | -0.01 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.484% | -13.8% | 251 |
| APPY@2007-08-28 | RIOT | 0.455% | 13.0% | 439 |
| BE@2018-07-25 | BE | -0.358% | -10.2% | 547 |
| PUMP@2017-03-17 | PUMP | 0.350% | 10.0% | 525 |
| MTSC@2004-01-02 |  | 0.298% | 8.5% | 2348 |
| FD@2004-01-02 | M | -0.286% | -8.2% | 2496 |
| NVAX@2004-01-02 | NVAX | -0.259% | -7.4% | 985 |
| AEGR@2010-10-22 | AEGR | 0.254% | 7.3% | 817 |
| GVA@2004-01-02 | GVA | -0.249% | -7.1% | 2517 |
| AMC@2013-12-18 | AMC | 0.244% | 7.0% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.02931 | 64.9% | -1.9015% | -5.4% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.02684 | -64.1% | 1.7189% | 4.9% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.03184 | 39.7% | -1.2653% | -3.6% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.02998 | -41.8% | 1.2519% | 3.6% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.03040 | -41.2% | 1.2514% | 3.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.01430 | 85.8% | -1.2275% | -3.5% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.02729 | 42.4% | -1.1574% | -3.3% |  |
| 2018-02-16 | APPY@2007-08-28 | RIOT | -0.03361 | -33.4% | 1.1217% | 3.2% |  |
| 2020-03-16 | PUMP@2017-03-17 | PUMP | -0.03190 | -33.5% | 1.0691% | 3.1% |  |
| 2018-10-26 | FLEX@2004-01-02 | FLEX | -0.02992 | -35.0% | 1.0477% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.45 | -0.43 | -0.58 |

## Trials

Trials in this window, every evaluation counted: **13,806**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
