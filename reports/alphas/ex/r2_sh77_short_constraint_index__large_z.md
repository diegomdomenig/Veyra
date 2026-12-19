# r2_sh77_short_constraint_index__large_z

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; the catalogue's index, the more liquid half only (gated), z transform (mirror).

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.11** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.12 / -0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.15 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -681% / 17% / -355% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.43 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / 0.04% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.63.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.14 | -0.11 |
| residual Sharpe after momentum and reversal | 0.12 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.13 |
| rank IC x 100 | 0.17 | 0.49 |
| IC t-stat | 2.43 | 3.06 |
| P&L t-stat, gross, unsmoothed | -0.41 | -0.32 |
| Sharpe, gross, best-net half-life | 0.11 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.11 | **0.12** | -0.06 | 0.03 | 0.01 |
| unsmoothed (h0) | -0.14 | -0.25 | -0.04 | 0.11 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.02 | -0.39 | 0.14 | -0.04 | -0.46 | -0.12 | -0.09 | -0.01 | 0.14 | 0.07 | 0.12 | 0.29 | 0.16 | -0.16 | 0.39 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | -0.14 | -1.77% | 1.14% | 9.1% |
| 2 | -0.46 | -0.07 | -1.19% | 0.75% | 5.9% |
| 5 | -0.40 | -0.07 | -1.02% | 0.60% | 4.7% |
| 10 | -0.34 | -0.05 | -0.86% | 0.49% | 3.9% |
| 20 | -0.26 | 0.00 | -0.65% | 0.41% | 3.3% |
| 40 | -0.17 | 0.07 | -0.43% | 0.36% | 2.9% |
| 60 | -0.13 | 0.11 | -0.32% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.18 | 0.18 | 0.17 | 0.16 | 0.16 | 0.18 | 0.17 | 0.18 | 0.19 | 0.19 | 0.17 | 0.17 | 0.18 | 0.17 | 0.17 | 0.17 | 0.17 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.28 | 0.02 | 0.85 | 0.24 | 0.28 | 0.02 |
| 2013 | -0.17 | -1.92 | -2.24 | -1.54 | -2.33 | -1.92 | -2.24 |
| 2014 | 0.51 | 2.54 | 2.24 | 1.62 | 0.86 | 2.54 | 2.24 |
| 2015 | 0.04 | 2.55 | 2.22 | 1.61 | 0.79 | 2.55 | 2.22 |
| 2016 | 0.18 | 1.50 | 1.20 | 0.66 | -0.06 | 1.50 | 1.20 |
| 2017 | 0.32 | 0.84 | 0.53 | 0.17 | -0.52 | 0.84 | 0.53 |
| 2018 | -0.47 | -2.44 | -2.76 | -1.40 | -2.13 | -2.44 | -2.76 |
| 2019 | 0.42 | 0.49 | 0.24 | 0.27 | -0.33 | 0.49 | 0.24 |
| 2020 | -0.00 | -2.12 | -2.31 | -1.90 | -2.24 | -2.12 | -2.31 |
| 2021 | 0.76 | 0.69 | 0.53 | -0.03 | -0.36 | 0.69 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.11

- Top 1% of name-days: -681% of the gross P&L (17% of the absolute contributions); top 10 names: -355%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.38% against 0.27%).
- Against the market: long side 0.21% a year (Sharpe 0.13), short side 0.04% (Sharpe 0.02; positive = its names lagged the market); long share 84%. Raw: long 8.07%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -50% | -0.13% | -0.59 | 0.01 |
| mid | 641% | 1.74% | 0.88 | 0.39 |
| high | -492% | -1.33% | -0.60 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.335% | -123.8% | 2517 |
| Z@2011-07-20 | Z | -0.101% | -37.4% | 2390 |
| W@2014-10-02 | W | -0.096% | -35.4% | 1573 |
| LCC@2005-09-27 | AAL | -0.092% | -33.9% | 2516 |
| X@2004-01-02 | X | -0.090% | -33.1% | 2517 |
| AMD@2004-01-02 | AMD | -0.088% | -32.5% | 1531 |
| SNAP@2017-03-02 | SNAP | -0.082% | -30.5% | 966 |
| GPRO@2014-06-26 | GPRO | 0.078% | 28.8% | 1242 |
| MDB@2017-10-19 | MDB | -0.078% | -28.8% | 795 |
| TTD@2016-09-21 | TTD | -0.076% | -28.2% | 1069 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00360 | 140.1% | 0.5051% | 18.7% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00460 | 68.7% | 0.3159% | 11.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00329 | 87.0% | -0.2864% | -10.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00300 | 85.8% | -0.2576% | -9.5% |  |
| 2013-04-09 | FSLR@2006-11-17 | FSLR | -0.00522 | 45.5% | -0.2378% | -8.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00224 | 99.8% | -0.2237% | -8.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00227 | -92.8% | 0.2109% | 7.8% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00281 | 74.6% | 0.2096% | 7.8% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | -0.00415 | -49.4% | 0.2053% | 7.6% |  |
| 2020-03-19 | CZR@2012-02-08 | CZR | -0.00475 | 42.6% | -0.2022% | -7.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: 635% of the gross P&L (15% of the absolute contributions); top 10 names: 270%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.28% against -0.37%).
- Against the market: long side 0.04% a year (Sharpe 0.02), short side -0.47% (Sharpe -0.17; positive = its names lagged the market); long share -10%. Raw: long 7.91%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | -0.00% | -0.14 | 0.00 |
| mid | -311% | 1.16% | 0.53 | 0.38 |
| high | 411% | -1.54% | -0.64 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.275% | 73.6% | 2517 |
| W@2014-10-02 | W | -0.113% | 30.3% | 1573 |
| AVII@2004-01-02 | SRPT | -0.097% | 25.9% | 2232 |
| CVNA@2017-04-28 | CVNA | -0.082% | 21.9% | 889 |
| GME@2004-01-02 | GME | -0.079% | 21.2% | 2222 |
| MDB@2017-10-19 | MDB | -0.077% | 20.5% | 795 |
| SQ@2015-11-19 | SQ | -0.076% | 20.3% | 1278 |
| SNAP@2017-03-02 | SNAP | -0.071% | 19.1% | 966 |
| TTD@2016-09-21 | TTD | -0.070% | 18.8% | 1069 |
| AMD@2004-01-02 | AMD | -0.068% | 18.2% | 1531 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00178 | 295.4% | 0.5268% | -14.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00305 | 140.1% | 0.4268% | -11.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00178 | 199.7% | -0.3551% | 9.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00377 | 85.8% | -0.3237% | 8.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00286 | 103.9% | -0.2970% | 8.0% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00402 | 68.7% | 0.2760% | -7.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00358 | 74.6% | 0.2670% | -7.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00303 | 87.0% | -0.2639% | 7.1% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | -0.00339 | 72.9% | -0.2469% | 6.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00245 | 97.6% | -0.2394% | 6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.20 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **76,582**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
