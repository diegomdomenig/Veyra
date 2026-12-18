# r2_fc12_expected_sue_next__w1

F = 0.35 sue + 0.20 sue[1] + 0.10 sue[2] - 0.25 sue[3] (seasonal EPS surprises, each clipped +-3, all public by the latest release): the catalogue's F on the __lag4_w1 book, in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 1.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.26** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.11 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.26 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -69% / 22% / 11% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 0.59 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / -0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 30% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.01 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.04 | -0.13 |
| residual Sharpe after momentum and reversal | 0.11 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.02 |
| rank IC x 100 | 0.05 | 0.08 |
| IC t-stat | 0.59 | 0.81 |
| P&L t-stat, gross, unsmoothed | -0.15 | -0.43 |
| Sharpe, gross, best-net half-life | 0.10 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.26 | **0.11** | 0.18 | 0.03 | 0.12 |
| unsmoothed (h0) | -0.04 | -0.08 | 0.11 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.14 | -0.02 | 0.04 | -0.02 | 0.05 | 0.33 | -0.02 | 0.14 | 0.12 | -0.12 | -0.15 | 0.05 | -0.10 | 0.20 | 0.18 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.93 | -0.04 | -4.36% | 4.08% | 32.4% |
| 2 | -0.81 | -0.05 | -2.25% | 2.03% | 16.1% |
| 5 | -0.81 | -0.10 | -1.98% | 1.62% | 12.9% |
| 10 | -0.70 | -0.02 | -1.70% | 1.51% | 12.0% |
| 20 | -0.36 | 0.26 | -0.87% | 1.26% | 10.0% |
| 40 | -0.35 | 0.01 | -0.67% | 0.43% | 3.4% |
| 60 | -0.24 | 0.10 | -0.47% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.08 | 0.10 | 0.22 | 0.13 | 0.09 | 0.13 | 0.11 | 0.15 | 0.02 | 0.03 | 0.10 | 0.20 | 0.23 | 0.13 | 0.17 | 0.08 | -0.09 | -0.06 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | 0.62 | 0.02 | -0.04 | -1.03 | -0.59 | -0.90 |
| 2013 | 0.05 | 0.77 | 0.11 | -0.25 | -1.22 | 0.12 | -0.35 |
| 2014 | 0.00 | 1.78 | 1.00 | -0.44 | -1.51 | 0.73 | 0.23 |
| 2015 | -0.04 | -0.38 | -0.98 | 0.29 | -0.53 | 0.04 | -0.28 |
| 2016 | -0.24 | -0.37 | -0.97 | -0.47 | -1.25 | -0.51 | -0.89 |
| 2017 | 0.29 | 0.72 | -0.04 | 0.32 | -0.68 | 0.25 | -0.09 |
| 2018 | -0.17 | -1.30 | -2.07 | -1.20 | -2.16 | 0.48 | 0.15 |
| 2019 | -0.19 | 0.67 | 0.10 | 0.37 | -0.45 | 0.34 | -0.02 |
| 2020 | 0.41 | 0.34 | -0.15 | 0.59 | -0.15 | -0.26 | -0.54 |
| 2021 | 0.16 | 0.22 | -0.45 | 0.16 | -0.95 | 0.97 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.26

- Top 1% of name-days: -69% of the gross P&L (22% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.61% against 0.62%).
- Against the market: long side 1.13% a year (Sharpe 0.58), short side -0.48% (Sharpe -0.23; positive = its names lagged the market); long share 174%. Raw: long 7.72%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 0.57% | 0.41 | 0.27 |
| mid | 39% | 0.24% | 0.17 | 0.29 |
| high | -32% | -0.20% | -0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MLNX@2007-02-08 |  | 0.105% | 17.1% | 1244 |
| SNV@2004-01-02 | SNV | 0.101% | 16.4% | 1250 |
| EQT@2004-01-02 | EQT | 0.092% | 15.0% | 1899 |
| MRCY@2004-01-02 | MRCY | -0.082% | -13.3% | 991 |
| WGOV@2004-01-02 | WWD | 0.081% | 13.2% | 1552 |
| EHTH@2006-10-13 | EHTH | 0.080% | 13.0% | 942 |
| BBT@2004-01-02 | TFC | -0.080% | -13.0% | 1787 |
| RNT@2004-01-02 | AAN | -0.078% | -12.6% | 1308 |
| PII@2004-01-02 | PII | -0.076% | -12.4% | 2022 |
| CMA@2004-01-02 | CMA | -0.076% | -12.4% | 990 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.01327 | -50.5% | 0.6701% | 10.9% |  |
| 2013-01-29 | SANM@2004-01-02 | SANM | 0.02588 | -21.7% | -0.5616% | -9.1% |  |
| 2017-07-20 | AVII@2004-01-02 | SRPT | 0.02718 | 20.1% | 0.5463% | 8.9% |  |
| 2012-04-27 | AMZN@2004-01-02 | AMZN | -0.03188 | 15.7% | -0.5020% | -8.2% |  |
| 2019-11-25 | LJPC@2004-01-02 | LJPC | 0.00906 | -53.6% | -0.4855% | -7.9% |  |
| 2018-02-07 | MTSI@2012-03-15 | MTSI | -0.01192 | -36.7% | 0.4376% | 7.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00499 | 84.4% | 0.4209% | 6.9% |  |
| 2012-04-19 | GILD@2004-01-02 | GILD | 0.03280 | 12.1% | 0.3968% | 6.5% |  |
| 2013-10-18 | ATHN@2007-09-20 | ATHN | -0.01646 | 24.1% | -0.3959% | -6.4% |  |
| 2018-10-18 | SNA@2004-01-02 | SNA | 0.04093 | -9.6% | -0.3933% | -6.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: -22% of the gross P&L (16% of the absolute contributions); top 10 names: 113%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.26% against -0.21%).
- Against the market: long side -0.34% a year (Sharpe -0.09), short side 0.19% (Sharpe 0.05; positive = its names lagged the market); long share 222%. Raw: long 3.05%, short -3.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -486% | 1.00% | 0.35 | 0.09 |
| mid | 202% | -0.41% | -0.14 | 0.10 |
| high | 384% | -0.79% | -0.30 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXPE@2004-01-02 | DXPE | 0.289% | -140.9% | 57 |
| ASPS@2009-08-10 | ASPS | -0.282% | 137.6% | 92 |
| PTCT@2013-06-20 | PTCT | -0.221% | 107.5% | 50 |
| ATHN@2007-09-20 |  | -0.207% | 100.9% | 79 |
| AVII@2004-01-02 | SRPT | -0.198% | 96.5% | 69 |
| MYGN@2004-01-02 | MYGN | -0.169% | 82.2% | 76 |
| SPWRA@2008-09-30 | SPWR | 0.153% | -74.5% | 87 |
| MHLD@2008-05-06 | MHLD | 0.137% | -66.6% | 46 |
| NIHD@2004-01-02 | NIHD | 0.135% | -65.9% | 25 |
| NKTR@2004-01-02 | NKTR | 0.131% | -63.7% | 62 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-10 | DXPE@2004-01-02 | DXPE | 0.03963 | 58.3% | 2.3089% | -112.7% |  |
| 2016-03-01 | ASPS@2009-08-10 | ASPS | 0.07754 | -28.4% | -2.2021% | 107.5% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.02692 | -64.0% | -1.7233% | 84.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.01798 | 87.7% | -1.5775% | 77.0% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.02483 | 62.5% | -1.5527% | 75.8% |  |
| 2016-08-10 | MYGN@2004-01-02 | MYGN | 0.03765 | -33.1% | -1.2475% | 60.9% |  |
| 2016-03-01 | PTCT@2013-06-20 | PTCT | 0.03641 | -30.5% | -1.1087% | 54.1% |  |
| 2021-05-10 | TTD@2016-09-21 | TTD | 0.04143 | -26.0% | -1.0763% | 52.5% |  |
| 2015-05-12 | RAX@2008-08-08 | RAX | 0.07921 | -13.5% | -1.0690% | 52.2% |  |
| 2016-08-10 | SPWRA@2008-09-30 | SPWR | -0.03527 | -30.2% | 1.0668% | -52.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.01 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **63,044**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
