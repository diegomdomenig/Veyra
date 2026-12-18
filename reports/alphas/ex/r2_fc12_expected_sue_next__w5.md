# r2_fc12_expected_sue_next__w5

F = 0.35 sue + 0.20 sue[1] + 0.10 sue[2] - 0.25 sue[3] (seasonal EPS surprises, each clipped +-3, all public by the latest release), in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 5 (FC12 b).

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.16** |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.03 / -0.41 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.15 / -0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -64% / 20% / 15% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.39 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.65 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / -0.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | -0.13 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.35 | -0.68 |
| residual Sharpe after momentum and reversal | -0.03 | -0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | -0.14 |
| rank IC x 100 | 0.09 | 0.09 |
| IC t-stat | 1.39 | 1.24 |
| P&L t-stat, gross, unsmoothed | -1.15 | -2.21 |
| Sharpe, gross, best-net half-life | 0.05 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.54 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.16 | **-0.03** | 0.19 | 0.02 | 0.18 |
| unsmoothed (h0) | -0.35 | -0.41 | 0.11 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.17 | 0.00 | 0.03 | -0.03 | -0.01 | 0.47 | -0.02 | 0.19 | 0.16 | -0.16 | -0.21 | 0.03 | -0.11 | 0.28 | 0.32 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.22 | -0.35 | -5.86% | 4.07% | 32.3% |
| 2 | -0.83 | -0.14 | -2.93% | 2.28% | 18.1% |
| 5 | -0.85 | -0.03 | -1.88% | 1.65% | 13.1% |
| 10 | -0.65 | 0.16 | -1.34% | 1.45% | 11.5% |
| 20 | -0.47 | 0.04 | -0.79% | 0.61% | 4.9% |
| 40 | -0.41 | 0.00 | -0.68% | 0.44% | 3.5% |
| 60 | -0.33 | 0.05 | -0.57% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.10 | 0.05 | 0.08 | 0.06 | 0.09 | 0.12 | 0.10 | 0.03 | 0.01 | -0.01 | 0.06 | 0.11 | 0.13 | 0.15 | 0.21 | 0.21 | 0.15 | 0.12 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 1.37 | 0.52 | 0.28 | -0.72 | 1.63 | 1.20 |
| 2013 | 0.29 | 0.82 | -0.14 | 0.02 | -0.95 | 0.37 | -0.16 |
| 2014 | -0.06 | 1.84 | 0.85 | -0.50 | -1.53 | -0.06 | -0.62 |
| 2015 | 0.15 | 0.30 | -0.41 | -0.00 | -0.86 | 0.27 | -0.10 |
| 2016 | 0.02 | -0.55 | -1.38 | 0.08 | -0.69 | -1.05 | -1.43 |
| 2017 | 0.27 | -0.73 | -1.72 | -1.25 | -2.21 | -0.55 | -1.01 |
| 2018 | 0.08 | -0.64 | -1.68 | -0.28 | -1.43 | -0.06 | -0.46 |
| 2019 | -0.25 | -0.16 | -0.93 | -1.29 | -2.07 | 0.24 | -0.19 |
| 2020 | 0.11 | -0.29 | -0.86 | -0.35 | -1.16 | -0.61 | -0.88 |
| 2021 | 0.21 | 0.28 | -0.56 | -0.00 | -0.76 | 0.93 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.16

- Top 1% of name-days: -64% of the gross P&L (20% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.30% against 0.32%).
- Against the market: long side 0.16% a year (Sharpe 0.08), short side 0.18% (Sharpe 0.09; positive = its names lagged the market); long share 47%. Raw: long 6.87%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 100% | 0.32% | 0.28 | 0.25 |
| mid | -15% | -0.05% | -0.04 | 0.27 |
| high | 15% | 0.05% | 0.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RI@2004-01-02 | RT | 0.100% | 31.0% | 371 |
| WFSL@2004-01-02 | WAFD | -0.076% | -23.5% | 1892 |
| QSC@2004-01-02 |  | 0.073% | 22.7% | 269 |
| RF@2004-01-02 | RF | 0.072% | 22.3% | 2065 |
| NIHD@2004-01-02 | NIHD | 0.066% | 20.6% | 214 |
| ASPS@2009-08-10 | ASPS | -0.064% | -19.9% | 1287 |
| UMPQ@2004-01-02 | UMPQ | -0.062% | -19.3% | 1788 |
| ADTN@2004-01-02 | ADTN | -0.062% | -19.2% | 1714 |
| WDFC@2004-01-02 | WDFC | 0.062% | 19.2% | 709 |
| RNT@2004-01-02 | PRG | -0.060% | -18.4% | 1466 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | ADTN@2004-01-02 | ADTN | 0.04977 | -19.2% | -0.9581% | -29.7% |  |
| 2014-01-16 | AVII@2004-01-02 | SRPT | 0.01430 | 40.1% | 0.5742% | 17.8% |  |
| 2014-10-09 | RI@2004-01-02 | RT | 0.03649 | 15.2% | 0.5547% | 17.2% |  |
| 2017-07-12 | MSM@2004-01-02 | MSM | 0.03783 | -14.1% | -0.5328% | -16.5% |  |
| 2012-07-11 | ADTN@2004-01-02 | ADTN | -0.02995 | -15.4% | 0.4605% | 14.3% |  |
| 2015-07-10 | HELE@2004-01-02 | HELE | 0.03862 | -10.7% | -0.4125% | -12.8% |  |
| 2015-10-09 | HELE@2004-01-02 | HELE | 0.05211 | 7.3% | 0.3827% | 11.9% |  |
| 2016-01-13 | CMA@2004-01-02 | CMA | -0.08009 | -4.8% | 0.3827% | 11.9% |  |
| 2020-04-15 | FIXX@2018-03-28 | FIXX | -0.01351 | -27.8% | 0.3752% | 11.6% |  |
| 2020-04-13 | WDFC@2004-01-02 | WDFC | -0.03076 | -12.1% | 0.3708% | 11.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.35

- Top 1% of name-days: 114% of the gross P&L (26% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe -0.36 (return a year -1.65% against -1.66%).
- Against the market: long side -1.28% a year (Sharpe -0.31), short side -0.37% (Sharpe -0.09; positive = its names lagged the market); long share 78%. Raw: long 3.97%, short -5.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | -0.15% | -0.05 | 0.15 |
| mid | 34% | -0.57% | -0.21 | 0.16 |
| high | 56% | -0.94% | -0.29 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMER@2009-10-08 | OMER | 0.348% | -20.9% | 149 |
| ANF@2004-01-02 | ANF | -0.306% | 18.4% | 165 |
| FL@2004-01-02 | FL | -0.305% | 18.3% | 186 |
| DKS@2004-01-02 | DKS | -0.302% | 18.1% | 184 |
| BLI@2004-01-02 | BIG | -0.237% | 14.2% | 91 |
| CTRN@2005-05-18 | CTRN | 0.225% | -13.5% | 95 |
| FBST@2004-01-02 | EFOI | -0.197% | 11.8% | 16 |
| ASPS@2009-08-10 | ASPS | -0.192% | 11.5% | 215 |
| MENT@2004-01-02 | MENT | -0.191% | 11.5% | 92 |
| MRVL@2004-01-02 | MRVL | 0.180% | -10.8% | 165 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-03-10 | FBST@2004-01-02 | EFOI | 0.04451 | -40.9% | -1.8207% | 11.0% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | 0.02867 | 58.3% | 1.6705% | -10.0% |  |
| 2021-08-12 | XONE@2013-02-07 | XONE | -0.03649 | 45.1% | -1.6470% | 9.9% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.02087 | -72.3% | -1.5093% | 9.1% |  |
| 2019-12-05 | DLTH@2015-11-20 | DLTH | -0.05993 | 24.6% | -1.4734% | 8.9% |  |
| 2020-03-03 | OMER@2009-10-08 | OMER | 0.02538 | 55.4% | 1.4051% | -8.5% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | -0.03980 | 34.4% | -1.3708% | 8.2% |  |
| 2018-08-24 | HIBB@2004-01-02 | HIBB | 0.04449 | -30.2% | -1.3432% | 8.1% |  |
| 2020-05-13 | INFN@2007-06-07 | INFN | 0.05035 | -25.3% | -1.2761% | 7.7% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.02004 | 62.5% | -1.2534% | 7.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.04 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **61,154**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
