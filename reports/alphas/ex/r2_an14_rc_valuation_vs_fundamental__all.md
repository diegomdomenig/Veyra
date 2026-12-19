# r2_an14_rc_valuation_vs_fundamental__all

Control: every rating change, sign a, DECAY 42.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.77 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -60% / 16% / 30% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 3.51 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 3.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.49% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 0.33% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.60 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.50 | 0.44 |
| residual Sharpe after momentum and reversal | 0.52 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.68 |
| rank IC x 100 | 0.17 | 0.20 |
| IC t-stat | 3.51 | 3.76 |
| P&L t-stat, gross, unsmoothed | 1.62 | 1.47 |
| Sharpe, gross, best-net half-life | 0.70 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.70 | **0.52** | 0.14 | 0.04 | 0.17 |
| unsmoothed (h0) | 0.50 | 0.50 | 0.10 | -0.05 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.03 | -0.01 | 0.09 | 0.02 | -0.11 | 0.38 | -0.14 | 0.12 | 0.01 | -0.22 | -0.12 | -0.11 | -0.07 | 0.11 | 0.25 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.50 | -0.90% | 1.64% | 13.0% |
| 2 | -0.39 | 0.36 | -0.73% | 1.16% | 9.2% |
| 5 | -0.31 | 0.34 | -0.56% | 0.93% | 7.4% |
| 10 | -0.19 | 0.39 | -0.33% | 0.75% | 5.9% |
| 20 | -0.02 | 0.48 | -0.03% | 0.58% | 4.6% |
| 40 | 0.18 | 0.62 | 0.29% | 0.46% | 3.6% |
| 60 | 0.30 | 0.70 | 0.49% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.13 | 0.14 | 0.13 | 0.14 | 0.16 | 0.16 | 0.13 | 0.14 | 0.13 | 0.14 | 0.12 | 0.12 | 0.10 | 0.07 | 0.07 | 0.09 | 0.08 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.79 | 0.37 | 0.63 | -0.50 | 0.79 | 0.37 |
| 2013 | 0.53 | 1.82 | 1.29 | 3.29 | 2.10 | 1.82 | 1.29 |
| 2014 | 0.15 | 2.18 | 1.70 | 1.14 | 0.01 | 2.18 | 1.70 |
| 2015 | 0.23 | 1.83 | 1.38 | 2.37 | 1.23 | 1.83 | 1.38 |
| 2016 | 0.18 | -1.53 | -1.89 | -0.53 | -1.53 | -1.53 | -1.89 |
| 2017 | 0.04 | 0.88 | 0.42 | -0.09 | -1.26 | 0.88 | 0.42 |
| 2018 | -0.09 | 0.38 | -0.10 | -1.26 | -2.30 | 0.38 | -0.10 |
| 2019 | 0.20 | 0.82 | 0.35 | 0.40 | -0.60 | 0.82 | 0.35 |
| 2020 | 0.01 | -1.21 | -1.53 | -0.66 | -1.35 | -1.21 | -1.53 |
| 2021 | 0.34 | 2.58 | 2.28 | 0.91 | 0.19 | 2.58 | 2.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.70

- Top 1% of name-days: -60% of the gross P&L (16% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.23% against 1.15%).
- Against the market: long side 0.77% a year (Sharpe 0.66), short side 0.33% (Sharpe 0.25; positive = its names lagged the market); long share 70%. Raw: long 8.65%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.36% | 0.55 | 0.19 |
| mid | 36% | 0.42% | 0.43 | 0.32 |
| high | 33% | 0.38% | 0.32 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.102% | 8.9% | 464 |
| AVII@2004-01-02 | SRPT | -0.082% | -7.2% | 2328 |
| XEC@2004-01-02 |  | 0.060% | 5.2% | 2475 |
| SOLR@2008-07-24 |  | 0.058% | 5.1% | 506 |
| AR@2013-10-10 | AR | 0.056% | 4.9% | 1117 |
| FB@2012-05-18 | FB | 0.056% | 4.8% | 2162 |
| WLL@2004-01-02 | WLL | 0.051% | 4.5% | 1971 |
| PBF@2012-12-13 | PBF | -0.049% | -4.3% | 1326 |
| CMG@2006-01-26 | CMG | 0.047% | 4.1% | 2517 |
| TNDM@2013-11-14 | TNDM | 0.046% | 4.0% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00362 | 199.7% | -0.7224% | -6.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00303 | 85.8% | -0.2602% | -2.3% |  |
| 2020-04-22 | SNAP@2017-03-02 | SNAP | 0.00619 | 36.7% | 0.2275% | 2.0% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00348 | 62.5% | 0.2175% | 1.9% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | -0.00829 | 26.0% | -0.2157% | -1.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00230 | -92.8% | 0.2135% | 1.9% | yes |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00211 | 97.6% | -0.2058% | -1.8% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.00647 | 29.6% | 0.1916% | 1.7% |  |
| 2021-06-02 | DPHC@2019-04-17 | RIDE | -0.00949 | 19.7% | -0.1874% | -1.6% |  |
| 2021-06-14 | DPHC@2019-04-17 | RIDE | -0.00884 | -18.8% | 0.1666% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: -67% of the gross P&L (12% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.15% against 0.99%).
- Against the market: long side 0.93% a year (Sharpe 0.61), short side 0.04% (Sharpe 0.02; positive = its names lagged the market); long share 96%. Raw: long 8.82%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.27% | 0.31 | 0.16 |
| mid | 54% | 0.53% | 0.47 | 0.31 |
| high | 19% | 0.19% | 0.13 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.076% | 7.7% | 1101 |
| IPOA@2017-09-29 | SPCE | 0.071% | 7.2% | 250 |
| APA@2004-01-02 | APA | -0.070% | -7.1% | 1519 |
| NFLX@2004-01-02 | NFLX | 0.067% | 6.8% | 1954 |
| AMD@2004-01-02 | AMD | 0.066% | 6.7% | 1121 |
| XEC@2004-01-02 |  | 0.066% | 6.7% | 1674 |
| RIMM@2004-01-02 | BB | 0.065% | 6.6% | 1407 |
| OXY@2004-01-02 | OXY | -0.065% | -6.6% | 1840 |
| RRC@2004-01-02 | RRC | -0.062% | -6.3% | 1723 |
| TLRY@2018-07-19 | TLRY | 0.061% | 6.2% | 310 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00229 | 199.7% | -0.4573% | -4.6% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.00663 | -46.1% | -0.3062% | -3.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00402 | 74.6% | -0.3000% | -3.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00271 | 106.0% | 0.2872% | 2.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00291 | -92.8% | 0.2696% | 2.7% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00190 | 130.4% | -0.2478% | -2.5% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | 0.00446 | 55.3% | 0.2464% | 2.5% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00325 | 70.5% | -0.2287% | -2.3% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.00467 | 48.9% | -0.2287% | -2.3% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.00431 | -51.5% | 0.2220% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.18 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **89,301**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
