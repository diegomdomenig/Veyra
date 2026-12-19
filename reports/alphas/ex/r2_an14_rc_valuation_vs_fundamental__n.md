# r2_an14_rc_valuation_vs_fundamental__n

Cell N only (no target direction parsed), sign a, DECAY 42.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.38 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.59 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -91% / 17% / 11% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 3.23 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 2.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.18% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.41 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.33 | 0.27 |
| residual Sharpe after momentum and reversal | 0.38 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.49 |
| rank IC x 100 | 0.15 | 0.14 |
| IC t-stat | 3.23 | 2.76 |
| P&L t-stat, gross, unsmoothed | 1.10 | 0.91 |
| Sharpe, gross, best-net half-life | 0.51 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.51 | **0.38** | 0.05 | 0.04 | 0.03 |
| unsmoothed (h0) | 0.33 | 0.29 | 0.04 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.11 | -0.01 | 0.06 | 0.04 | -0.09 | 0.16 | -0.13 | 0.07 | -0.07 | -0.15 | -0.04 | -0.06 | -0.02 | 0.05 | 0.12 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | 0.33 | -1.23% | 1.69% | 13.4% |
| 2 | -0.44 | 0.26 | -0.90% | 1.20% | 9.5% |
| 5 | -0.37 | 0.25 | -0.72% | 0.96% | 7.6% |
| 10 | -0.28 | 0.27 | -0.52% | 0.77% | 6.1% |
| 20 | -0.16 | 0.34 | -0.26% | 0.59% | 4.7% |
| 40 | -0.01 | 0.44 | -0.01% | 0.46% | 3.6% |
| 60 | 0.09 | 0.51 | 0.13% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.11 | 0.11 | 0.10 | 0.11 | 0.10 | 0.10 | 0.08 | 0.08 | 0.07 | 0.08 | 0.06 | 0.08 | 0.07 | 0.07 | 0.07 | 0.07 | 0.04 | 0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | -0.02 | -0.39 | 0.23 | -0.69 | -0.02 | -0.39 |
| 2013 | 0.29 | 1.57 | 1.03 | 2.78 | 1.64 | 1.57 | 1.03 |
| 2014 | 0.18 | 1.50 | 1.03 | 0.83 | -0.24 | 1.50 | 1.03 |
| 2015 | 0.29 | 1.54 | 1.06 | 1.35 | 0.29 | 1.54 | 1.06 |
| 2016 | 0.09 | -0.82 | -1.21 | -0.20 | -1.19 | -0.82 | -1.21 |
| 2017 | 0.04 | 1.07 | 0.58 | 0.31 | -0.83 | 1.07 | 0.58 |
| 2018 | -0.07 | 0.56 | 0.05 | -1.43 | -2.49 | 0.56 | 0.05 |
| 2019 | 0.05 | 0.30 | -0.21 | -0.16 | -1.10 | 0.30 | -0.21 |
| 2020 | 0.15 | -1.40 | -1.75 | 0.30 | -0.39 | -1.40 | -1.75 |
| 2021 | 0.27 | 2.21 | 1.86 | -0.08 | -0.74 | 2.21 | 1.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.51

- Top 1% of name-days: -91% of the gross P&L (17% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 0.88% against 0.79%).
- Against the market: long side 0.56% a year (Sharpe 0.47), short side 0.18% (Sharpe 0.14; positive = its names lagged the market); long share 76%. Raw: long 8.44%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.43% | 0.66 | 0.19 |
| mid | 5% | 0.04% | 0.04 | 0.32 |
| high | 40% | 0.32% | 0.29 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.106% | -13.4% | 2328 |
| SNAP@2017-03-02 | SNAP | 0.067% | 8.5% | 967 |
| AR@2013-10-10 | AR | 0.064% | 8.1% | 1117 |
| SOLR@2008-07-24 |  | 0.062% | 7.9% | 356 |
| FB@2012-05-18 | FB | 0.058% | 7.3% | 2162 |
| PBF@2012-12-13 | PBF | -0.058% | -7.3% | 1326 |
| XEC@2004-01-02 |  | 0.055% | 6.9% | 2475 |
| SWN@2004-01-02 | SWN | -0.054% | -6.9% | 1702 |
| CLR@2007-05-15 | CLR | 0.052% | 6.5% | 2517 |
| AG@2010-12-15 | AG | -0.051% | -6.4% | 1447 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00506 | 199.7% | -1.0110% | -12.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00329 | -92.8% | 0.3054% | 3.9% | yes |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.00315 | 67.1% | 0.2116% | 2.7% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.00705 | 29.6% | 0.2086% | 2.6% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00346 | -55.0% | 0.1904% | 2.4% |  |
| 2020-03-09 | MRO@2004-01-02 | MRO | -0.00403 | -46.9% | 0.1890% | 2.4% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | -0.00711 | 26.0% | -0.1849% | -2.3% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00253 | 71.9% | 0.1818% | 2.3% |  |
| 2020-04-22 | SNAP@2017-03-02 | SNAP | 0.00494 | 36.7% | 0.1814% | 2.3% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00335 | -51.9% | 0.1735% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: -109% of the gross P&L (12% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.87% against 0.71%).
- Against the market: long side 0.63% a year (Sharpe 0.37), short side 0.08% (Sharpe 0.04; positive = its names lagged the market); long share 89%. Raw: long 8.51%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.39% | 0.40 | 0.16 |
| mid | 11% | 0.08% | 0.06 | 0.31 |
| high | 35% | 0.25% | 0.16 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.097% | -13.6% | 888 |
| SOLR@2008-07-24 |  | 0.087% | 12.3% | 126 |
| RRC@2004-01-02 | RRC | -0.085% | -11.9% | 1398 |
| TLRY@2018-07-19 | TLRY | 0.083% | 11.7% | 207 |
| PBF@2012-12-13 | PBF | -0.079% | -11.1% | 761 |
| CLF@2004-01-02 | CLF | 0.075% | 10.6% | 852 |
| MWK@2019-06-12 | ATER | -0.075% | -10.6% | 65 |
| MRO@2004-01-02 | MRO | 0.072% | 10.2% | 1573 |
| CREE@2004-01-02 | WOLF | -0.067% | -9.4% | 1609 |
| SM@2004-01-02 | SM | -0.066% | -9.2% | 1344 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00370 | 199.7% | -0.7394% | -10.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00469 | -92.8% | 0.4352% | 6.1% | yes |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.00905 | -46.1% | -0.4177% | -5.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00385 | 106.0% | 0.4080% | 5.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00403 | 95.2% | -0.3840% | -5.4% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.00675 | 54.5% | -0.3677% | -5.2% |  |
| 2014-12-09 | GDP@2004-01-02 | GDP | -0.00884 | 38.2% | -0.3376% | -4.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00272 | 112.4% | 0.3058% | 4.3% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.00564 | -53.5% | 0.3017% | 4.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00289 | 99.8% | -0.2883% | -4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.11 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **89,455**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
