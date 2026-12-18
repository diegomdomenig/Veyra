# r2_pr20_semibeta_spread__mc_corr_blend

Rank of ρN ⟂ ρ plus rank of −ρM⁻ ⟂ ρ (exact centring, monthly).

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.20 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 2.24 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.58 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / 0.49% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.53 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.51 | 0.52 |
| residual Sharpe after momentum and reversal | 0.20 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.49 |
| rank IC x 100 | 0.22 | 0.23 |
| IC t-stat | 2.24 | 2.05 |
| P&L t-stat, gross, unsmoothed | 1.58 | 1.63 |
| Sharpe, gross, best-net half-life | 0.49 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.24 |
| best-net half-life | 10 | 5 |
| style R² | 0.33 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.20** | 0.15 | 0.13 | 0.19 |
| unsmoothed (h0) | 0.51 | 0.20 | 0.15 | 0.13 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | 0.18 | 0.10 | -0.09 | 0.21 | 0.32 | -0.16 | 0.44 | -0.02 | -0.24 | -0.22 | -0.18 | -0.18 | 0.32 | 0.33 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.51 | 0.25% | 0.47% | 3.7% |
| 2 | 0.13 | 0.48 | 0.24% | 0.42% | 3.3% |
| 5 | 0.15 | 0.49 | 0.28% | 0.38% | 3.0% |
| 10 | 0.16 | 0.49 | 0.30% | 0.35% | 2.8% |
| 20 | 0.15 | 0.47 | 0.27% | 0.31% | 2.5% |
| 40 | 0.11 | 0.41 | 0.19% | 0.29% | 2.3% |
| 60 | 0.06 | 0.36 | 0.11% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.20 | 0.20 | 0.19 | 0.18 | 0.19 | 0.18 | 0.18 | 0.19 | 0.18 | 0.18 | 0.17 | 0.16 | 0.16 | 0.16 | 0.16 | 0.17 | 0.17 | 0.17 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 0.84 | 0.26 | 0.84 | 0.26 | 0.76 | 0.28 |
| 2013 | 0.31 | 0.41 | -0.25 | 0.41 | -0.25 | 0.29 | -0.24 |
| 2014 | -0.14 | 0.21 | -0.30 | 0.21 | -0.30 | 0.44 | -0.00 |
| 2015 | 0.13 | 0.97 | 0.53 | 0.97 | 0.53 | 0.80 | 0.43 |
| 2016 | -0.02 | -0.69 | -1.00 | -0.69 | -1.00 | -0.86 | -1.11 |
| 2017 | 0.81 | 1.40 | 0.91 | 1.40 | 0.91 | 1.60 | 1.21 |
| 2018 | -0.34 | -1.10 | -1.68 | -1.10 | -1.68 | -1.10 | -1.60 |
| 2019 | 0.03 | 0.36 | -0.10 | 0.36 | -0.10 | 0.34 | -0.04 |
| 2020 | 0.69 | 1.87 | 1.61 | 1.87 | 1.61 | 2.14 | 1.87 |
| 2021 | 0.44 | 0.32 | 0.05 | 0.32 | 0.05 | 0.26 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: 43% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.91% against 0.97%).
- Against the market: long side 0.52% a year (Sharpe 0.48), short side 0.46% (Sharpe 0.46; positive = its names lagged the market); long share 53%. Raw: long 8.38%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.04% | -0.05 | 0.34 |
| mid | 47% | 0.46% | 0.46 | 0.33 |
| high | 57% | 0.56% | 0.56 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.045% | 4.6% | 2331 |
| NFLX@2004-01-02 | NFLX | 0.036% | 3.7% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.036% | -3.7% | 985 |
| FIZ@2004-01-02 | FIZZ | -0.032% | -3.3% | 1471 |
| SOLR@2008-07-24 |  | 0.030% | 3.1% | 506 |
| MRNA@2018-12-07 | MRNA | -0.030% | -3.0% | 525 |
| SIG@2004-11-16 | SIG | 0.028% | 2.9% | 2517 |
| AKN@2004-11-24 | AKRX | -0.028% | -2.9% | 1761 |
| URI@2004-01-02 | URI | -0.028% | -2.9% | 2517 |
| SAVE@2011-05-26 | SAVE | 0.028% | 2.9% | 2412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00103 | 199.7% | -0.2056% | -2.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00103 | 140.1% | 0.1446% | 1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00049 | 295.4% | 0.1442% | 1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00072 | 193.5% | -0.1384% | -1.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00119 | 109.7% | -0.1304% | -1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00073 | 172.2% | -0.1252% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00080 | 145.0% | 0.1158% | 1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00089 | 130.0% | -0.1155% | -1.2% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00144 | 74.3% | -0.1073% | -1.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00102 | 103.9% | -0.1061% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.23 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **11,580**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
