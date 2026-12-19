# r2_an34_pt_against_price

Target moved against the price (Benzinga analyst items, route (c): old target = the same broker's previous valid target within 400 days): |dT| >= 0.03, |gapP| >= 0.05 and sign(dT) != sign(gapP), gapP = ln(P[k-1] / P[k0-1]) the move since that target; x = sign(dT) * (1 + min(|gapP|, 0.5) / 0.25), DECAY(x, k, 42) from row k; overlaps summed; gated z.

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.22 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.33 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 38% / 6% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.43 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.62 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | 0.98% |
| daily turnover | 6.6% |
| cost-model cost a year | 4.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.44% / -0.47% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 62% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.39 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.18 | 0.39 |
| residual Sharpe after momentum and reversal | 0.22 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.40 |
| rank IC x 100 | 0.02 | 0.04 |
| IC t-stat | 0.43 | 0.72 |
| P&L t-stat, gross, unsmoothed | 0.62 | 1.08 |
| Sharpe, gross, best-net half-life | 0.28 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.23 |
| best-net half-life | 5 | 0 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.28 | **0.22** | 0.12 | 0.09 | 0.01 |
| unsmoothed (h0) | 0.18 | 0.12 | 0.11 | 0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | 0.07 | 0.00 | 0.01 | -0.02 | 0.08 | -0.06 | 0.05 | -0.04 | -0.02 | -0.02 | -0.01 | -0.03 | 0.02 | 0.02 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.18 | -0.59% | 1.61% | 12.8% |
| 2 | 0.07 | 0.25 | 0.54% | 1.09% | 8.6% |
| 5 | 0.14 | 0.28 | 0.98% | 0.84% | 6.6% |
| 10 | 0.09 | 0.21 | 0.59% | 0.68% | 5.4% |
| 20 | -0.21 | -0.09 | -1.18% | 0.53% | 4.2% |
| 40 | -0.29 | -0.16 | -1.48% | 0.46% | 3.6% |
| 60 | -0.14 | -0.01 | -0.69% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.05 | 0.01 | 0.01 | 0.03 | 0.03 | 0.02 | 0.03 | -0.01 | 0.03 | 0.04 | 0.05 | 0.08 | 0.11 | 0.01 | 0.04 | 0.05 | 0.06 | 0.07 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | -0.73 | -0.85 | -0.05 | -0.26 | -0.73 | -0.85 |
| 2013 | 0.19 | 0.30 | 0.09 | 0.32 | -0.02 | 0.30 | 0.09 |
| 2014 | -0.15 | 0.83 | 0.72 | 0.01 | -0.30 | 0.83 | 0.72 |
| 2015 | -0.06 | -0.24 | -0.36 | -0.22 | -0.44 | -0.24 | -0.36 |
| 2016 | -0.13 | -0.27 | -0.38 | -0.54 | -0.75 | -0.27 | -0.38 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.01 | -0.06 | -0.19 | -0.90 | -1.10 | -0.06 | -0.19 |
| 2019 | -0.21 | -0.20 | -0.44 | -0.31 | -0.70 | -0.20 | -0.44 |
| 2020 | 0.19 | 1.00 | 0.76 | 1.23 | 0.85 | 1.00 | 0.76 |
| 2021 | 0.23 | 1.40 | 1.17 | 1.33 | 1.05 | 1.40 | 1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.28

- Top 1% of name-days: 24% of the gross P&L (38% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 2.07% against 1.98%).
- Against the market: long side 2.44% a year (Sharpe 0.43), short side -0.47% (Sharpe -0.08; positive = its names lagged the market); long share 124%. Raw: long 8.61%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 1.05% | 0.37 | 0.09 |
| mid | 102% | 2.01% | 0.37 | 0.19 |
| high | -55% | -1.08% | -0.25 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZONA@2004-01-02 | RPRX | 1.045% | 52.7% | 147 |
| FB@2012-05-18 | FB | 0.726% | 36.6% | 1136 |
| AUXL@2004-07-23 |  | 0.710% | 35.8% | 99 |
| TKMR@2010-11-15 | TKMR | -0.583% | -29.4% | 93 |
| AERI@2013-10-25 | AERI | -0.502% | -25.3% | 621 |
| PXD@2004-01-02 | PXD | -0.479% | -24.2% | 869 |
| PLCM@2004-01-02 | PLCM | -0.406% | -20.5% | 379 |
| CLR@2007-05-15 | CLR | 0.405% | 20.5% | 932 |
| SGY@2004-01-02 | SGY | -0.405% | -20.4% | 172 |
| ICPT@2012-10-11 | ICPT | -0.401% | -20.3% | 864 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.14474 | 44.9% | 6.4973% | 32.8% |  |
| 2014-10-17 | ZONA@2004-01-02 | RPRX | -0.15004 | -40.0% | 5.9960% | 30.3% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | -0.09268 | 57.2% | -5.3011% | -26.8% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.08210 | 50.0% | -4.1080% | -20.8% |  |
| 2015-10-07 | TTPH@2013-03-20 | TTPH | -0.24775 | 11.5% | -2.8553% | -14.4% |  |
| 2014-09-18 | ZONA@2004-01-02 | RPRX | -0.12417 | -21.7% | 2.6898% | 13.6% |  |
| 2015-09-28 | TTPH@2013-03-20 | TTPH | -0.18762 | -13.3% | 2.4919% | 12.6% |  |
| 2015-10-08 | AERI@2013-10-25 | AERI | 0.20953 | -11.6% | -2.4354% | -12.3% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.08095 | 29.6% | 2.3967% | 12.1% |  |
| 2015-10-07 | AERI@2013-10-25 | AERI | 0.17995 | 12.4% | 2.2375% | 11.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: 52% of the gross P&L (16% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 1.12% against 1.16%).
- Against the market: long side 1.33% a year (Sharpe 0.25), short side -0.19% (Sharpe -0.04; positive = its names lagged the market); long share 117%. Raw: long 7.21%, short -6.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -59% | -0.69% | -0.25 | 0.08 |
| mid | 100% | 1.16% | 0.25 | 0.16 |
| high | 59% | 0.68% | 0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AERI@2013-10-25 | AERI | -0.950% | -82.1% | 133 |
| FB@2012-05-18 | FB | 0.574% | 49.6% | 332 |
| CLR@2007-05-15 | CLR | 0.537% | 46.4% | 153 |
| SGY@2004-01-02 | SGY | -0.435% | -37.6% | 66 |
| RHAT@2004-01-02 | RHT | -0.433% | -37.4% | 314 |
| TTPH@2013-03-20 | TTPH | 0.415% | 35.8% | 13 |
| ZONA@2004-01-02 | RPRX | 0.378% | 32.7% | 16 |
| TLRY@2018-07-19 | TLRY | 0.361% | 31.2% | 102 |
| IPOA@2017-09-29 | SPCE | 0.286% | 24.7% | 37 |
| MELI@2007-08-10 | MELI | -0.273% | -23.6% | 105 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.06370 | 74.3% | 4.7338% | 41.0% |  |
| 2014-10-17 | ZONA@2004-01-02 | RPRX | -0.11201 | -40.0% | 4.4761% | 38.7% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.07812 | 45.4% | -3.5453% | -30.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.02937 | -89.9% | -2.6397% | -22.8% | yes |
| 2015-09-21 | TTPH@2013-03-20 | TTPH | -0.19205 | -13.5% | 2.5882% | 22.4% |  |
| 2015-09-24 | TTPH@2013-03-20 | TTPH | -0.25874 | -8.6% | 2.2254% | 19.3% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.04338 | 50.0% | -2.1704% | -18.8% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.03406 | 61.9% | 2.1087% | 18.2% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | 0.06314 | 30.5% | 1.9279% | 16.7% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.04997 | -38.1% | -1.9016% | -16.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.01 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **91,905**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
