# r2_fl18_accountability_cluster__xs_b_first

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; only pairs where the 5.02 came strictly before the warning, and only when the firm's 5.02 count in the 63 sessions to t0 beats its own habit (the 504 sessions before, scaled) by at least 1; half-life 42 sessions, cut at 168.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.79 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.70 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 52% / 16% |
| rank IC (1 session ahead), mean | -0.0048 |
| IC information ratio, annualised | -0.72 |
| IC t-stat (Newey-West, 10 lags) | -2.35 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0086 / -1.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.35 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.60 |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 3.31% |
| daily turnover | 5.2% |
| cost-model cost a year | 3.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.80% / 5.00% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.63 |
| residual Sharpe after momentum and reversal | 0.79 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.60 |
| rank IC x 100 | -0.48 | 0.04 |
| IC t-stat | -2.35 | 0.27 |
| P&L t-stat, gross, unsmoothed | 2.35 | 1.90 |
| Sharpe, gross, best-net half-life | 0.76 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 | 0.52 |
| best-net half-life | 0 | 0 |
| style R² | 0.06 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.79** | 0.20 | -0.14 | 0.03 |
| unsmoothed (h0) | 0.76 | 0.79 | 0.20 | -0.14 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.10 | -0.05 | 0.06 | -0.03 | -0.09 | 0.13 | 0.11 | 0.04 | 0.15 | -0.10 | -0.09 | -0.07 | -0.04 | 0.06 | 0.06 | 0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.60 | 0.76 | 3.31% | 0.66% | 5.2% |
| 2 | 0.56 | 0.70 | 3.07% | 0.53% | 4.2% |
| 5 | 0.50 | 0.64 | 2.76% | 0.48% | 3.8% |
| 10 | 0.43 | 0.56 | 2.34% | 0.45% | 3.6% |
| 20 | 0.34 | 0.47 | 1.79% | 0.43% | 3.4% |
| 40 | 0.21 | 0.34 | 1.00% | 0.40% | 3.2% |
| 60 | 0.13 | 0.27 | 0.58% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.48 | -0.46 | -0.46 | -0.47 | -0.48 | -0.47 | -0.46 | -0.45 | -0.44 | -0.44 | -0.44 | -0.44 | -0.48 | -0.48 | -0.50 | -0.48 | -0.48 | -0.49 | -0.48 | -0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.80 | 0.13 | -0.07 | 0.13 | -0.07 | 0.13 | -0.07 |
| 2013 | -0.27 | 0.49 | 0.25 | 0.49 | 0.25 | 0.49 | 0.25 |
| 2014 | -1.29 | -0.81 | -1.09 | -0.81 | -1.09 | -0.81 | -1.09 |
| 2015 | -0.61 | 1.21 | 1.02 | 1.21 | 1.02 | 1.21 | 1.02 |
| 2016 | 0.56 | 0.44 | 0.27 | 0.44 | 0.27 | 0.44 | 0.27 |
| 2017 | -0.69 | 1.40 | 1.20 | 1.40 | 1.20 | 1.40 | 1.20 |
| 2018 | 0.35 | 2.63 | 2.50 | 2.63 | 2.50 | 2.63 | 2.50 |
| 2019 | 0.08 | -1.21 | -1.40 | -1.21 | -1.40 | -1.21 | -1.40 |
| 2020 | -0.19 | 0.98 | 0.85 | 0.98 | 0.85 | 0.98 | 0.85 |
| 2021 | -1.91 | 0.91 | 0.77 | 0.91 | 0.77 | 0.91 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: -11% of the gross P&L (52% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 3.73% against 4.22%).
- Against the market: long side -0.80% a year (Sharpe -0.33), short side 5.00% (Sharpe 0.82; positive = its names lagged the market); long share -19%. Raw: long 7.07%, short -2.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 3.68% | 0.90 | 0.38 |
| mid | 1% | 0.03% | 0.01 | 0.33 |
| high | 12% | 0.51% | 0.17 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPY@2007-08-28 | RIOT | 0.675% | 16.0% | 439 |
| PUMP@2017-03-17 | PUMP | 0.659% | 15.6% | 525 |
| DY@2004-01-02 | DY | -0.511% | -12.1% | 2517 |
| MTSC@2004-01-02 |  | 0.407% | 9.6% | 2348 |
| ACET@2004-01-02 | ACET | 0.398% | 9.4% | 585 |
| NTRA@2015-07-02 | NTRA | -0.398% | -9.4% | 838 |
| AEGR@2010-10-22 | AEGR | 0.370% | 8.8% | 817 |
| GVA@2004-01-02 | GVA | -0.353% | -8.4% | 2517 |
| WCC@2004-01-02 | WCC | -0.283% | -6.7% | 2517 |
| WFR@2004-01-02 | SUNE | -0.280% | -6.6% | 671 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.04214 | -64.1% | 2.6995% | 6.4% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.05114 | -41.8% | 2.1357% | 5.1% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.05068 | 39.7% | -2.0136% | -4.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.02230 | 85.8% | -1.9134% | -4.5% |  |
| 2018-02-16 | APPY@2007-08-28 | RIOT | -0.05387 | -33.4% | 1.7977% | 4.3% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.04289 | -41.2% | 1.7651% | 4.2% |  |
| 2020-03-16 | PUMP@2017-03-17 | PUMP | -0.05025 | -33.5% | 1.6840% | 4.0% |  |
| 2020-03-18 | CIR@2004-01-02 | CIR | -0.05076 | -32.2% | 1.6334% | 3.9% |  |
| 2018-07-17 | APPY@2007-08-28 | RIOT | -0.03664 | 37.6% | -1.3789% | -3.3% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.02672 | -51.5% | 1.3751% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.43 | -0.46 | -0.40 |

## Trials

Trials in this window, every evaluation counted: **14,422**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
