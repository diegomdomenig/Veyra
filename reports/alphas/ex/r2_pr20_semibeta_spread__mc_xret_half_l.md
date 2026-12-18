# r2_pr20_semibeta_spread__mc_xret_half_l

__mc_xret in the more liquid half only (ranks 1-1,000).

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.08** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.05 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.07 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -408% / 15% / -3% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.89 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.07 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 0.02% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | -0.01 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | -0.02 | -0.05 |
| residual Sharpe after momentum and reversal | -0.05 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | -0.03 |
| rank IC x 100 | 0.08 | 0.03 |
| IC t-stat | 0.89 | 0.33 |
| P&L t-stat, gross, unsmoothed | -0.07 | -0.15 |
| Sharpe, gross, best-net half-life | 0.08 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.22 |
| best-net half-life | 40 | 40 |
| style R² | 0.19 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.08 | **-0.05** | 0.06 | 0.05 | 0.03 |
| unsmoothed (h0) | -0.02 | -0.11 | 0.07 | 0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.11 | 0.18 | 0.08 | -0.07 | 0.12 | 0.15 | -0.10 | 0.33 | -0.05 | -0.16 | -0.10 | -0.14 | -0.09 | 0.27 | 0.19 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | -0.02 | -1.23% | 0.93% | 7.4% |
| 2 | -0.39 | -0.02 | -0.85% | 0.56% | 4.5% |
| 5 | -0.31 | 0.02 | -0.67% | 0.46% | 3.6% |
| 10 | -0.26 | 0.05 | -0.55% | 0.40% | 3.1% |
| 20 | -0.22 | 0.07 | -0.45% | 0.35% | 2.7% |
| 40 | -0.20 | 0.08 | -0.41% | 0.31% | 2.5% |
| 60 | -0.21 | 0.06 | -0.43% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.05 | 0.06 | 0.09 | 0.07 | 0.07 | 0.06 | 0.06 | 0.05 | 0.06 | 0.06 | 0.05 | 0.05 | 0.06 | 0.05 | 0.03 | 0.05 | 0.05 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | -0.83 | -1.17 | -0.42 | -1.07 | -0.83 | -1.17 |
| 2013 | 0.23 | 1.71 | 1.37 | 1.48 | 0.81 | 1.71 | 1.37 |
| 2014 | -0.16 | 0.10 | -0.23 | -0.28 | -0.96 | 0.10 | -0.23 |
| 2015 | -0.09 | -0.43 | -0.78 | -0.52 | -1.19 | -0.43 | -0.78 |
| 2016 | 0.21 | -0.91 | -1.15 | -0.37 | -0.87 | -0.91 | -1.15 |
| 2017 | 0.91 | 2.24 | 1.96 | 2.55 | 1.91 | 2.24 | 1.96 |
| 2018 | -0.33 | -0.14 | -0.52 | -1.43 | -2.17 | -0.14 | -0.52 |
| 2019 | 0.04 | -1.01 | -1.37 | -0.89 | -1.55 | -1.01 | -1.37 |
| 2020 | 0.00 | 1.37 | 1.08 | 0.73 | 0.26 | 1.37 | 1.08 |
| 2021 | -0.08 | -0.86 | -1.04 | -0.67 | -1.07 | -0.86 | -1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.08

- Top 1% of name-days: -408% of the gross P&L (15% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.14% against 0.15%).
- Against the market: long side 0.15% a year (Sharpe 0.07), short side 0.02% (Sharpe 0.01; positive = its names lagged the market); long share 89%. Raw: long 8.00%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.01% | 0.13 | 0.01 |
| mid | -259% | -0.40% | -0.33 | 0.37 |
| high | 350% | 0.53% | 0.33 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.067% | 43.6% | 2517 |
| AMC@2013-12-18 | AMC | -0.064% | -41.8% | 1007 |
| GME@2004-01-02 | GME | -0.063% | -41.2% | 2284 |
| SHOP@2015-05-21 | SHOP | 0.062% | 40.4% | 1358 |
| IMMU@2004-01-02 |  | -0.057% | -37.5% | 775 |
| NVAX@2004-01-02 | NVAX | -0.057% | -37.5% | 907 |
| PBYI@2012-10-19 | PBYI | 0.057% | 37.2% | 1950 |
| AMD@2004-01-02 | AMD | 0.056% | 36.8% | 1531 |
| REGN@2004-01-02 | REGN | -0.055% | -35.9% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.051% | 33.1% | 2322 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00240 | 295.4% | 0.7105% | 46.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00297 | 95.2% | -0.2825% | -18.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00269 | 98.0% | -0.2637% | -17.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00120 | 199.7% | -0.2401% | -15.7% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | 0.00329 | 56.7% | 0.1869% | 12.3% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00286 | 64.9% | -0.1858% | -12.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00136 | 134.8% | -0.1831% | -12.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00130 | 140.1% | 0.1820% | 11.9% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | 0.00324 | 55.9% | 0.1810% | 11.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00208 | -84.5% | 0.1756% | 11.5% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: 713% of the gross P&L (13% of the absolute contributions); top 10 names: 98%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.01% against -0.05%).
- Against the market: long side 0.07% a year (Sharpe 0.03), short side -0.10% (Sharpe -0.05; positive = its names lagged the market); long share -202%. Raw: long 7.92%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | -0.00% | -0.10 | 0.00 |
| mid | 654% | -0.34% | -0.25 | 0.36 |
| high | -555% | 0.28% | 0.17 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | -0.086% | 166.6% | 749 |
| GME@2004-01-02 | GME | -0.080% | 156.4% | 2255 |
| VRX@2004-01-02 | BHC | 0.070% | -136.5% | 2517 |
| AMC@2013-12-18 | AMC | -0.068% | 132.1% | 579 |
| MRNA@2018-12-07 | MRNA | -0.065% | 126.8% | 524 |
| NFLX@2004-01-02 | NFLX | 0.062% | -120.7% | 2517 |
| TDSC@2004-01-02 | DDD | -0.062% | 120.5% | 1814 |
| SM@2004-01-02 | SM | 0.061% | -119.7% | 2287 |
| SPWRA@2008-09-30 | SPWR | 0.060% | -116.3% | 1555 |
| SHOP@2015-05-21 | SHOP | 0.057% | -111.1% | 1358 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00145 | 295.4% | 0.4277% | -83.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00165 | 199.7% | -0.3297% | 64.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00301 | 95.2% | -0.2863% | 55.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00286 | 98.0% | -0.2807% | 54.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00288 | 87.0% | -0.2505% | 48.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00182 | 134.8% | -0.2452% | 47.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00272 | -84.5% | 0.2296% | -44.8% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00306 | 74.6% | 0.2279% | -44.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00150 | 140.1% | 0.2104% | -41.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00186 | 108.0% | 0.2007% | -39.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.89 | -0.02 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **10,628**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
