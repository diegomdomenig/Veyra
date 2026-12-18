# r2_fc12_expected_sue_next__lag4_w5

The lag-four term alone, -sue[3] (clipped +-3), on the main's book: in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 5.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.81 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.84 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 23% / 22% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 1.50 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0059 / 2.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -1.77 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 18.1% |
| cost-model cost a year | 9.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.12% / 1.83% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.88 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.44 | 0.12 |
| residual Sharpe after momentum and reversal | 0.81 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.87 |
| rank IC x 100 | 0.10 | 0.10 |
| IC t-stat | 1.50 | 1.39 |
| P&L t-stat, gross, unsmoothed | 1.31 | 0.37 |
| Sharpe, gross, best-net half-life | 0.82 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.08 |
| best-net half-life | 2 | 2 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.84 | **0.81** | 0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.44 | 0.44 | -0.01 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.03 | 0.01 | -0.03 | -0.01 | 0.02 | -0.00 | -0.05 | 0.06 | 0.03 | 0.01 | -0.03 | 0.03 | -0.02 | 0.01 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.44 | -2.10% | 4.06% | 32.2% |
| 2 | 0.14 | 0.82 | 0.50% | 2.28% | 18.1% |
| 5 | -0.07 | 0.84 | -0.14% | 1.65% | 13.1% |
| 10 | -0.24 | 0.66 | -0.45% | 1.45% | 11.5% |
| 20 | -0.54 | 0.03 | -0.83% | 0.63% | 5.0% |
| 40 | -0.85 | -0.38 | -1.24% | 0.44% | 3.5% |
| 60 | -0.89 | -0.45 | -1.32% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.14 | 0.15 | 0.14 | 0.18 | 0.05 | 0.04 | -0.00 | 0.02 | -0.06 | -0.01 | -0.01 | -0.00 | -0.01 | 0.04 | 0.03 | -0.00 | -0.03 | -0.03 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 1.89 | 1.24 | 1.42 | 0.45 | 1.95 | 1.25 |
| 2013 | -0.06 | 0.95 | -0.11 | -0.35 | -1.22 | -0.24 | -0.95 |
| 2014 | -0.25 | 1.09 | 0.02 | -1.87 | -2.71 | -0.26 | -1.12 |
| 2015 | 0.11 | 1.39 | 0.42 | 0.81 | -0.29 | 1.76 | 0.90 |
| 2016 | 0.22 | 3.80 | 2.89 | 2.24 | 1.39 | 3.32 | 2.71 |
| 2017 | 0.34 | 2.64 | 1.51 | 0.58 | -0.44 | 2.63 | 1.66 |
| 2018 | -0.20 | -0.43 | -1.43 | 0.14 | -0.75 | 0.48 | -0.34 |
| 2019 | 0.18 | 0.54 | -0.45 | 1.02 | 0.26 | 0.65 | 0.14 |
| 2020 | 0.25 | -0.95 | -1.67 | 0.45 | -0.38 | -0.38 | -1.08 |
| 2021 | 0.24 | -1.62 | -2.52 | 0.22 | -0.68 | -0.47 | -1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.84

- Top 1% of name-days: 85% of the gross P&L (23% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.65% against 1.68%).
- Against the market: long side 0.93% a year (Sharpe 0.44), short side 0.76% (Sharpe 0.36; positive = its names lagged the market); long share 55%. Raw: long 5.44%, short -3.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 1.02% | 0.83 | 0.21 |
| mid | 14% | 0.24% | 0.20 | 0.22 |
| high | 25% | 0.42% | 0.33 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SCH@2004-01-02 | SCHW | -0.120% | -7.1% | 1665 |
| PNFP@2004-01-02 | PNFP | 0.118% | 7.0% | 1499 |
| CMA@2004-01-02 | CMA | 0.107% | 6.4% | 1684 |
| WDFC@2004-01-02 | WDFC | 0.106% | 6.3% | 579 |
| FLXN@2014-02-12 | FLXN | 0.079% | 4.7% | 504 |
| SCSS@2004-01-02 | SNBR | 0.079% | 4.7% | 1154 |
| BMI@2004-01-02 | BMI | -0.071% | -4.2% | 1441 |
| GMCR@2004-01-02 |  | -0.071% | -4.2% | 385 |
| RI@2004-01-02 | RT | 0.070% | 4.2% | 301 |
| C@2004-01-02 | C | 0.068% | 4.0% | 1678 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-09 | RI@2004-01-02 | RT | -0.05032 | -12.1% | 0.6099% | 3.6% |  |
| 2019-10-10 | ADTN@2004-01-02 | ADTN | 0.03105 | -19.2% | -0.5976% | -3.6% |  |
| 2012-07-11 | HCSG@2004-01-02 | HCSG | 0.06499 | 7.4% | 0.4801% | 2.9% |  |
| 2017-10-17 | SYNT@2004-01-02 | SYNT | 0.01707 | 27.2% | 0.4648% | 2.8% |  |
| 2020-04-15 | FIXX@2018-03-28 | FIXX | -0.01635 | -27.8% | 0.4539% | 2.7% |  |
| 2020-04-08 | FIXX@2018-03-28 | FIXX | -0.05031 | 8.2% | -0.4134% | -2.5% |  |
| 2012-10-17 | CYMI@2004-01-02 | CYMI | 0.00684 | 49.4% | 0.3380% | 2.0% |  |
| 2014-07-10 | WDFC@2004-01-02 | WDFC | -0.04646 | -7.2% | 0.3333% | 2.0% |  |
| 2017-07-12 | MSM@2004-01-02 | MSM | -0.02350 | -14.1% | 0.3309% | 2.0% |  |
| 2016-03-10 | CCRN@2004-01-02 | CCRN | -0.01369 | -23.4% | 0.3209% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: 26% of the gross P&L (25% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 2.34% against 2.08%).
- Against the market: long side 0.54% a year (Sharpe 0.13), short side 1.55% (Sharpe 0.35; positive = its names lagged the market); long share 26%. Raw: long 5.78%, short -3.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 1.24% | 0.38 | 0.15 |
| mid | 27% | 0.55% | 0.20 | 0.15 |
| high | 14% | 0.29% | 0.11 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANF@2004-01-02 | ANF | 0.451% | 21.7% | 165 |
| MOV@2004-01-02 | MOV | 0.344% | 16.6% | 96 |
| EXPR@2010-05-13 | EXPR | 0.321% | 15.4% | 93 |
| SCVL@2004-01-02 | SCVL | -0.291% | -14.0% | 44 |
| ASPS@2009-08-10 | ASPS | -0.251% | -12.1% | 215 |
| IRF@2004-01-02 |  | -0.249% | -12.0% | 46 |
| BONT@2004-01-02 | BONT | -0.240% | -11.5% | 44 |
| NVEE@2013-09-30 | NVEE | 0.238% | 11.5% | 78 |
| FL@2004-01-02 | FL | -0.226% | -10.9% | 186 |
| STGS@2004-01-02 | SSI | 0.224% | 10.8% | 62 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.05048 | 47.2% | -2.3835% | -11.5% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.04444 | 43.1% | -1.9139% | -9.2% |  |
| 2019-03-08 | NVEE@2013-09-30 | NVEE | -0.05640 | -32.3% | 1.8205% | 8.8% |  |
| 2019-12-05 | DLTH@2015-11-20 | DLTH | 0.06598 | 24.6% | 1.6222% | 7.8% |  |
| 2021-08-12 | XONE@2013-02-07 | XONE | -0.03531 | 45.1% | -1.5940% | -7.7% |  |
| 2016-12-01 | EXPR@2010-05-13 | EXPR | -0.07298 | -20.4% | 1.4859% | 7.2% |  |
| 2018-08-24 | HIBB@2004-01-02 | HIBB | 0.04880 | -30.2% | -1.4733% | -7.1% |  |
| 2018-05-11 | SYMC@2004-01-02 | SYMC | 0.04404 | -33.1% | -1.4579% | -7.0% |  |
| 2013-12-04 | EXPR@2010-05-13 | EXPR | 0.05748 | -23.0% | -1.3210% | -6.4% |  |
| 2020-05-14 | VRTU@2007-08-03 | VRTU | -0.06310 | -20.7% | 1.3053% | 6.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.06 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **62,246**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
