# r2_an14_rc_valuation_vs_fundamental__nov

Every rating change except V, sign a, DECAY 42 (does dropping V help the all-changes book?).

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.71 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -76% / 16% / 31% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.20 |
| IC t-stat (Newey-West, 10 lags) | 3.81 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 3.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 0.23% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.53 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.50 | 0.40 |
| residual Sharpe after momentum and reversal | 0.45 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.62 |
| rank IC x 100 | 0.19 | 0.21 |
| IC t-stat | 3.81 | 3.96 |
| P&L t-stat, gross, unsmoothed | 1.64 | 1.35 |
| Sharpe, gross, best-net half-life | 0.64 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.64 | **0.45** | 0.19 | 0.04 | 0.25 |
| unsmoothed (h0) | 0.50 | 0.49 | 0.13 | -0.05 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | -0.00 | 0.02 | 0.09 | 0.02 | -0.10 | 0.47 | -0.12 | 0.17 | 0.05 | -0.26 | -0.16 | -0.15 | -0.11 | 0.14 | 0.31 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.50 | -0.85% | 1.64% | 13.0% |
| 2 | -0.37 | 0.35 | -0.73% | 1.16% | 9.2% |
| 5 | -0.31 | 0.31 | -0.60% | 0.93% | 7.4% |
| 10 | -0.22 | 0.33 | -0.40% | 0.75% | 5.9% |
| 20 | -0.06 | 0.42 | -0.11% | 0.58% | 4.6% |
| 40 | 0.14 | 0.55 | 0.24% | 0.46% | 3.6% |
| 60 | 0.27 | 0.64 | 0.46% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.16 | 0.16 | 0.15 | 0.15 | 0.15 | 0.15 | 0.13 | 0.14 | 0.12 | 0.12 | 0.11 | 0.10 | 0.10 | 0.08 | 0.06 | 0.07 | 0.06 | 0.09 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.66 | 0.27 | 0.66 | -0.43 | 0.66 | 0.27 |
| 2013 | 0.49 | 1.68 | 1.20 | 3.18 | 2.06 | 1.68 | 1.20 |
| 2014 | 0.20 | 1.87 | 1.41 | 1.24 | 0.10 | 1.87 | 1.41 |
| 2015 | 0.34 | 1.69 | 1.26 | 2.35 | 1.24 | 1.69 | 1.26 |
| 2016 | 0.14 | -1.50 | -1.84 | -0.40 | -1.39 | -1.50 | -1.84 |
| 2017 | 0.00 | 0.72 | 0.28 | -0.15 | -1.29 | 0.72 | 0.28 |
| 2018 | -0.10 | 0.41 | -0.06 | -1.29 | -2.31 | 0.41 | -0.06 |
| 2019 | 0.20 | 0.33 | -0.09 | 0.22 | -0.73 | 0.33 | -0.09 |
| 2020 | 0.17 | -0.67 | -0.96 | -0.29 | -0.92 | -0.67 | -0.96 |
| 2021 | 0.29 | 2.43 | 2.14 | 0.62 | -0.07 | 2.43 | 2.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.64

- Top 1% of name-days: -76% of the gross P&L (16% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.22% against 1.12%).
- Against the market: long side 0.85% a year (Sharpe 0.71), short side 0.23% (Sharpe 0.17; positive = its names lagged the market); long share 79%. Raw: long 8.72%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.41% | 0.63 | 0.19 |
| mid | 29% | 0.33% | 0.34 | 0.32 |
| high | 34% | 0.38% | 0.31 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.108% | 9.7% | 464 |
| AVII@2004-01-02 | SRPT | -0.090% | -8.0% | 2328 |
| XEC@2004-01-02 |  | 0.061% | 5.5% | 2475 |
| SOLR@2008-07-24 |  | 0.061% | 5.4% | 506 |
| FB@2012-05-18 | FB | 0.060% | 5.3% | 2162 |
| AR@2013-10-10 | AR | 0.055% | 4.9% | 1117 |
| TNDM@2013-11-14 | TNDM | 0.048% | 4.3% | 903 |
| PBF@2012-12-13 | PBF | -0.048% | -4.3% | 1326 |
| AMD@2004-01-02 | AMD | 0.048% | 4.2% | 1532 |
| CMG@2006-01-26 | CMG | 0.047% | 4.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00401 | 199.7% | -0.8005% | -7.2% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00311 | 85.8% | -0.2671% | -2.4% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | -0.00909 | 26.0% | -0.2365% | -2.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00248 | -92.8% | 0.2300% | 2.1% | yes |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00368 | 62.5% | 0.2300% | 2.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00223 | 97.6% | -0.2179% | -1.9% |  |
| 2020-04-22 | SNAP@2017-03-02 | SNAP | 0.00588 | 36.7% | 0.2162% | 1.9% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.00652 | 29.6% | 0.1931% | 1.7% |  |
| 2021-06-02 | DPHC@2019-04-17 | RIDE | -0.00862 | 19.7% | -0.1703% | -1.5% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.00248 | 67.1% | 0.1665% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: -83% of the gross P&L (12% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.22% against 1.04%).
- Against the market: long side 0.95% a year (Sharpe 0.62), short side 0.08% (Sharpe 0.05; positive = its names lagged the market); long share 92%. Raw: long 8.83%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.36% | 0.40 | 0.16 |
| mid | 45% | 0.47% | 0.41 | 0.31 |
| high | 20% | 0.21% | 0.14 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.079% | 7.5% | 1097 |
| APA@2004-01-02 | APA | -0.076% | -7.3% | 1451 |
| NFLX@2004-01-02 | NFLX | 0.076% | 7.3% | 1891 |
| XEC@2004-01-02 |  | 0.068% | 6.5% | 1662 |
| TLRY@2018-07-19 | TLRY | 0.068% | 6.5% | 279 |
| RIMM@2004-01-02 | BB | 0.066% | 6.4% | 1362 |
| AMD@2004-01-02 | AMD | 0.066% | 6.4% | 1121 |
| OXY@2004-01-02 | OXY | -0.064% | -6.1% | 1816 |
| AVII@2004-01-02 | SRPT | -0.064% | -6.1% | 1083 |
| RRC@2004-01-02 | RRC | -0.062% | -5.9% | 1620 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00268 | 199.7% | -0.5359% | -5.2% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.00698 | -46.1% | -0.3223% | -3.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00418 | 74.6% | -0.3116% | -3.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00285 | 106.0% | 0.3016% | 2.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00305 | -92.8% | 0.2831% | 2.7% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00190 | 130.4% | -0.2481% | -2.4% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.00488 | 48.9% | -0.2390% | -2.3% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00330 | 70.5% | -0.2327% | -2.2% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00263 | 83.4% | -0.2197% | -2.1% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.00424 | -51.5% | 0.2183% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.21 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **89,343**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
