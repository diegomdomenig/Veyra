# r2_fl18_accountability_cluster__b_first_w21

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 21 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; only pairs where the 5.02 came strictly before the warning; half-life 42 sessions, cut at 168.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -217% / 47% / -89% |
| rank IC (1 session ahead), mean | -0.0047 |
| IC information ratio, annualised | -0.70 |
| IC t-stat (Newey-West, 10 lags) | -2.35 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0116 / -2.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.84% |
| daily turnover | 4.7% |
| cost-model cost a year | 2.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.37% / 2.00% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.42 | 0.30 |
| residual Sharpe after momentum and reversal | 0.45 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.30 |
| rank IC x 100 | -0.47 | 0.08 |
| IC t-stat | -2.35 | 0.63 |
| P&L t-stat, gross, unsmoothed | 1.33 | 0.89 |
| Sharpe, gross, best-net half-life | 0.42 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.16 |
| best-net half-life | 0 | 0 |
| style R² | 0.05 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.42 | **0.45** | 0.11 | -0.09 | 0.02 |
| unsmoothed (h0) | 0.42 | 0.45 | 0.11 | -0.09 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.11 | -0.06 | 0.10 | -0.08 | -0.08 | 0.09 | 0.09 | 0.03 | 0.13 | -0.03 | -0.04 | -0.01 | 0.02 | 0.02 | 0.05 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.21 | 0.42 | 0.84% | 0.59% | 4.7% |
| 2 | 0.16 | 0.34 | 0.62% | 0.48% | 3.8% |
| 5 | 0.07 | 0.25 | 0.29% | 0.44% | 3.5% |
| 10 | 0.02 | 0.19 | 0.07% | 0.41% | 3.2% |
| 20 | -0.02 | 0.15 | -0.07% | 0.38% | 3.0% |
| 40 | -0.09 | 0.08 | -0.31% | 0.36% | 2.8% |
| 60 | -0.14 | 0.04 | -0.47% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.47 | -0.44 | -0.44 | -0.48 | -0.49 | -0.48 | -0.48 | -0.45 | -0.44 | -0.42 | -0.41 | -0.40 | -0.40 | -0.39 | -0.40 | -0.42 | -0.43 | -0.42 | -0.38 | -0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.83 | -1.88 | -2.15 | -1.88 | -2.15 | -1.88 | -2.15 |
| 2013 | -0.25 | 1.74 | 1.40 | 1.74 | 1.40 | 1.74 | 1.40 |
| 2014 | -1.11 | -0.28 | -0.57 | -0.28 | -0.57 | -0.28 | -0.57 |
| 2015 | -0.59 | 1.69 | 1.46 | 1.69 | 1.46 | 1.69 | 1.46 |
| 2016 | -0.33 | 1.14 | 0.92 | 1.14 | 0.92 | 1.14 | 0.92 |
| 2017 | -0.29 | 0.39 | 0.18 | 0.39 | 0.18 | 0.39 | 0.18 |
| 2018 | 0.38 | 0.88 | 0.67 | 0.88 | 0.67 | 0.88 | 0.67 |
| 2019 | -0.03 | 0.71 | 0.47 | 0.71 | 0.47 | 0.71 | 0.47 |
| 2020 | 0.09 | 0.93 | 0.77 | 0.93 | 0.77 | 0.93 | 0.77 |
| 2021 | -1.69 | -0.86 | -1.02 | -0.86 | -1.02 | -0.86 | -1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.42

- Top 1% of name-days: -217% of the gross P&L (47% of the absolute contributions); top 10 names: -89%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.50% against 1.68%).
- Against the market: long side -0.37% a year (Sharpe -0.18), short side 2.00% (Sharpe 0.42; positive = its names lagged the market); long share -23%. Raw: long 7.50%, short -5.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 1.36% | 0.46 | 0.40 |
| mid | 46% | 0.78% | 0.29 | 0.32 |
| high | -27% | -0.46% | -0.21 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.488% | -29.1% | 251 |
| PTC@2004-01-02 | PAR | -0.421% | -25.1% | 442 |
| ANF@2004-01-02 | ANF | -0.344% | -20.5% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.341% | -20.3% | 985 |
| EOLS@2018-02-08 | EOLS | 0.305% | 18.2% | 274 |
| PUMP@2017-03-17 | PUMP | 0.273% | 16.3% | 525 |
| FLR@2004-01-02 | FLR | -0.255% | -15.2% | 2517 |
| VRA@2010-10-21 | VRA | 0.240% | 14.3% | 2075 |
| WCC@2004-01-02 | WCC | -0.232% | -13.8% | 2517 |
| GVA@2004-01-02 | GVA | -0.230% | -13.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.02717 | 64.9% | -1.7625% | -10.5% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.01686 | 76.2% | -1.2846% | -7.7% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.02850 | 42.4% | -1.2087% | -7.2% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.01684 | -64.1% | 1.0784% | 6.4% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.02304 | 45.2% | -1.0418% | -6.2% |  |
| 2018-02-02 | ACET@2004-01-02 | ACET | -0.03614 | -27.4% | 0.9905% | 5.9% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.02229 | -41.8% | 0.9309% | 5.6% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | -0.02833 | 31.8% | -0.9020% | -5.4% |  |
| 2018-10-31 | MDR@2004-01-02 | MDR | -0.02236 | -39.9% | 0.8928% | 5.3% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.02116 | 39.7% | -0.8408% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | -0.29 | -0.46 |

## Trials

Trials in this window, every evaluation counted: **14,240**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
