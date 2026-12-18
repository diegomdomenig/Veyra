# r2_pm42_signed_volume_co__mag

Volume-weighted monthly return: sum w m_j TO_j / sum w TO_j, blocks 2-13.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.07 / -0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.33 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -44% / 18% / 40% |
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 3.15 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0056 / 3.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.75 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.93% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.41% / 0.16% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.08 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.23 | 0.02 |
| residual Sharpe after momentum and reversal | -0.07 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.09 |
| rank IC x 100 | 0.56 | 0.63 |
| IC t-stat | 3.15 | 2.65 |
| P&L t-stat, gross, unsmoothed | 0.75 | 0.06 |
| Sharpe, gross, best-net half-life | 0.33 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.88 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **-0.07** | 0.97 | -0.01 | 0.89 |
| unsmoothed (h0) | 0.23 | -0.27 | 1.00 | -0.05 | 0.89 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.17 | 0.19 | 0.01 | -0.04 | 0.03 | 0.91 | -0.00 | 0.37 | 0.16 | -0.33 | -0.38 | -0.26 | -0.29 | 0.29 | 0.88 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.23 | -0.73% | 1.60% | 12.7% |
| 2 | 0.02 | 0.23 | 0.07% | 0.78% | 6.2% |
| 5 | 0.07 | 0.23 | 0.33% | 0.55% | 4.4% |
| 10 | 0.10 | 0.25 | 0.49% | 0.45% | 3.6% |
| 20 | 0.13 | 0.27 | 0.64% | 0.39% | 3.1% |
| 40 | 0.16 | 0.29 | 0.77% | 0.36% | 2.9% |
| 60 | 0.20 | 0.33 | 0.93% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.55 | 0.56 | 0.56 | 0.57 | 0.58 | 0.60 | 0.61 | 0.60 | 0.60 | 0.61 | 0.59 | 0.56 | 0.54 | 0.54 | 0.56 | 0.57 | 0.59 | 0.59 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.38 | 0.21 | -0.36 | -0.88 | 0.38 | 0.21 |
| 2013 | 0.12 | 0.37 | 0.15 | -0.02 | -0.69 | 0.37 | 0.15 |
| 2014 | 0.49 | 0.55 | 0.34 | 1.08 | 0.50 | 0.55 | 0.34 |
| 2015 | 1.69 | 1.22 | 1.11 | 1.07 | 0.74 | 1.22 | 1.11 |
| 2016 | -0.05 | -1.42 | -1.56 | -1.17 | -1.66 | -1.42 | -1.56 |
| 2017 | 0.63 | 0.85 | 0.70 | 0.75 | 0.30 | 0.85 | 0.70 |
| 2018 | 1.09 | 0.62 | 0.48 | 1.13 | 0.69 | 0.62 | 0.48 |
| 2019 | -0.10 | -0.73 | -0.86 | -0.74 | -1.14 | -0.73 | -0.86 |
| 2020 | 0.77 | 0.36 | 0.27 | -0.11 | -0.36 | 0.36 | 0.27 |
| 2021 | 0.84 | 1.21 | 1.08 | 1.09 | 0.69 | 1.21 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: -44% of the gross P&L (18% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.54% against 1.53%).
- Against the market: long side 1.41% a year (Sharpe 0.49), short side 0.16% (Sharpe 0.06; positive = its names lagged the market); long share 90%. Raw: long 9.25%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | -0.43% | -0.24 | 0.34 |
| mid | 80% | 1.23% | 0.58 | 0.34 |
| high | 48% | 0.73% | 0.34 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.128% | 8.4% | 985 |
| ENPH@2012-03-30 | ENPH | 0.091% | 6.0% | 762 |
| ARWR@2004-09-03 | ARWR | 0.077% | 5.0% | 1202 |
| AMD@2004-01-02 | AMD | 0.071% | 4.6% | 1532 |
| OMI@2004-01-02 | OMI | 0.067% | 4.4% | 2367 |
| ARIA@2004-01-02 |  | 0.061% | 4.0% | 1257 |
| TGTX@2013-05-30 | TGTX | 0.058% | 3.8% | 1352 |
| EHTH@2006-10-13 | EHTH | 0.058% | 3.8% | 1824 |
| PTLA@2013-05-22 |  | -0.057% | -3.7% | 1219 |
| TSLA@2010-06-29 | TSLA | 0.057% | 3.7% | 2416 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00314 | 145.0% | 0.4558% | 3.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00209 | 193.5% | -0.4042% | -2.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00275 | 146.0% | -0.4021% | -2.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00326 | 98.0% | 0.3197% | 2.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00328 | 95.9% | 0.3142% | 2.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00291 | 96.0% | -0.2796% | -1.8% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00318 | -85.4% | -0.2716% | -1.8% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00272 | 95.1% | -0.2589% | -1.7% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00375 | 68.1% | -0.2550% | -1.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00280 | 87.7% | -0.2453% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: -69% of the gross P&L (17% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 1.07% against 1.13%).
- Against the market: long side 1.18% a year (Sharpe 0.44), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 9.01%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -37% | -0.42% | -0.24 | 0.33 |
| mid | 87% | 0.98% | 0.47 | 0.35 |
| high | 50% | 0.56% | 0.25 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.093% | 8.3% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.083% | 7.3% | 985 |
| ARIA@2004-01-02 |  | 0.068% | 6.0% | 1257 |
| ENPH@2012-03-30 | ENPH | 0.062% | 5.5% | 762 |
| TSLA@2010-06-29 | TSLA | 0.059% | 5.3% | 2416 |
| TROX@2012-06-18 | TROX | 0.058% | 5.2% | 1431 |
| PENN@2004-01-02 | PENN | 0.054% | 4.7% | 2517 |
| TGTX@2013-05-30 | TGTX | 0.053% | 4.7% | 1352 |
| OMI@2004-01-02 | OMI | 0.053% | 4.7% | 2367 |
| IMMU@2004-01-02 |  | 0.053% | 4.7% | 699 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00221 | 193.5% | -0.4284% | -3.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00325 | 130.0% | -0.4222% | -3.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00247 | 145.0% | 0.3585% | 3.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00363 | 95.2% | 0.3457% | 3.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00187 | 171.6% | -0.3205% | -2.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00207 | 146.0% | -0.3028% | -2.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00306 | 98.0% | 0.2995% | 2.7% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00290 | 89.7% | -0.2601% | -2.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00263 | 96.0% | -0.2526% | -2.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00240 | 97.6% | -0.2345% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.57 | 0.75 |

## Trials

Trials in this window, every evaluation counted: **37,214**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
