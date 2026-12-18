# r2_ea71_runup_reversal_into_release__w5

EA71: minus the industry-relative move over the last k sessions over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); k = 3, W(5), regular reporters, JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.21 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.42 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 44% / 63% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.53 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.92 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -2.77 |
| annual return, net of 5 bps | -1.04% |
| daily turnover | 28.3% |
| cost-model cost a year | 19.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.37% / -0.70% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 55% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.41 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.34 | 0.33 |
| residual Sharpe after momentum and reversal | 0.21 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.42 |
| rank IC x 100 | 0.04 | 0.11 |
| IC t-stat | 0.53 | 1.38 |
| P&L t-stat, gross, unsmoothed | 0.92 | 0.98 |
| Sharpe, gross, best-net half-life | 0.44 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.17 |
| best-net half-life | 2 | 2 |
| style R² | 0.10 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.44 | **0.21** | -0.00 | 0.50 | 0.09 |
| unsmoothed (h0) | 0.34 | 0.14 | 0.01 | 0.61 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.05 | 0.05 | -0.05 | 0.03 | 0.04 | 0.02 | -0.29 | 0.05 | -0.10 | 0.02 | 0.04 | 0.03 | 0.02 | 0.03 | 0.10 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.34 | -4.46% | 7.41% | 58.8% |
| 2 | -0.17 | 0.44 | -1.04% | 3.56% | 28.3% |
| 5 | -0.43 | 0.32 | -1.31% | 2.11% | 16.8% |
| 10 | -0.62 | 0.08 | -1.44% | 1.44% | 11.5% |
| 20 | -0.51 | 0.00 | -1.01% | 0.81% | 6.4% |
| 40 | -0.47 | -0.05 | -0.90% | 0.60% | 4.8% |
| 60 | -0.52 | -0.13 | -0.98% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.01 | -0.01 | -0.08 | 0.12 | 0.10 | 0.11 | 0.16 | 0.05 | 0.08 | 0.11 | -0.02 | 0.05 | -0.02 | 0.01 | -0.04 | -0.07 | -0.03 | 0.06 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.34 | 0.32 | -0.42 | 1.17 | 0.38 | 0.32 | -0.42 |
| 2015 | 0.07 | -0.64 | -1.46 | 0.25 | -0.94 | -0.64 | -1.46 |
| 2016 | 0.13 | 0.41 | -0.24 | -1.20 | -2.31 | 0.41 | -0.24 |
| 2017 | -0.13 | -0.37 | -1.10 | -0.05 | -1.19 | -0.37 | -1.10 |
| 2018 | 0.01 | 1.44 | 0.75 | 1.47 | 0.41 | 1.44 | 0.75 |
| 2019 | -0.25 | -0.42 | -1.10 | -2.03 | -2.80 | -0.42 | -1.10 |
| 2020 | 0.20 | 2.35 | 1.79 | 2.16 | 1.45 | 2.35 | 1.79 |
| 2021 | 0.02 | -0.14 | -0.96 | 1.06 | 0.09 | -0.14 | -0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.44

- Top 1% of name-days: 73% of the gross P&L (44% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 2.47% against 2.68%).
- Against the market: long side 3.37% a year (Sharpe 0.68), short side -0.70% (Sharpe -0.15; positive = its names lagged the market); long share 126%. Raw: long 6.73%, short -4.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.70% | 0.18 | 0.19 |
| mid | 41% | 1.10% | 0.29 | 0.20 |
| high | 33% | 0.87% | 0.27 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | 0.442% | 16.5% | 193 |
| SAIC@2013-09-30 | SAIC | 0.437% | 16.3% | 206 |
| HQY@2014-07-31 | HQY | 0.413% | 15.4% | 274 |
| GCO@2004-01-02 | GCO | 0.351% | 13.1% | 348 |
| FRAN@2011-07-22 | FRAN | 0.351% | 13.1% | 138 |
| CTR@2004-01-02 | CATO | -0.338% | -12.6% | 359 |
| AIR@2004-01-02 | AIR | 0.314% | 11.7% | 252 |
| RHAT@2004-01-02 | RHT | -0.284% | -10.6% | 90 |
| COUP@2016-10-06 | COUP | -0.272% | -10.2% | 186 |
| DOCU@2018-04-27 | DOCU | 0.272% | 10.2% | 87 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.03221 | 124.5% | 4.0102% | 15.0% |  |
| 2020-04-01 | VRNT@2004-01-02 | VRNT | -0.16331 | -15.0% | 2.4572% | 9.2% |  |
| 2020-03-24 | SAIC@2013-09-30 | SAIC | 0.12181 | 18.7% | 2.2827% | 8.5% |  |
| 2016-06-09 | RH@2012-11-02 | RH | -0.10570 | -21.2% | 2.2446% | 8.4% |  |
| 2017-12-13 | FNSR@2004-01-02 | FNSR | 0.09458 | 22.8% | 2.1563% | 8.1% |  |
| 2016-03-30 | LULU@2007-07-30 | LULU | 0.19277 | 10.7% | 2.0649% | 7.7% |  |
| 2019-09-05 | REVG@2017-01-27 | REVG | -0.08105 | -24.3% | 1.9712% | 7.4% |  |
| 2015-10-07 | GPN@2004-01-02 | GPN | 0.17689 | 11.1% | 1.9671% | 7.4% |  |
| 2016-12-08 | MW@2004-01-02 | TLRD | -0.04915 | 39.7% | -1.9500% | -7.3% |  |
| 2014-12-05 | FRAN@2011-07-22 | FRAN | 0.06318 | 30.5% | 1.9293% | 7.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: 49% of the gross P&L (33% of the absolute contributions); top 10 names: 91%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 2.73% against 3.09%).
- Against the market: long side 1.59% a year (Sharpe 0.20), short side 1.53% (Sharpe 0.22; positive = its names lagged the market); long share 51%. Raw: long 5.30%, short -2.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.11% | 0.18 | 0.17 |
| mid | 36% | 1.11% | 0.19 | 0.17 |
| high | 28% | 0.87% | 0.19 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | 0.829% | 26.8% | 68 |
| FRAN@2011-07-22 | FRAN | 0.740% | 23.9% | 47 |
| GCO@2004-01-02 | GCO | 0.696% | 22.5% | 129 |
| ZAGG@2009-11-10 | ZAGG | 0.638% | 20.7% | 66 |
| URBN@2004-01-02 | URBN | -0.600% | -19.4% | 211 |
| HQY@2014-07-31 | HQY | 0.496% | 16.0% | 124 |
| PETX@2013-06-27 | PETX | 0.470% | 15.2% | 29 |
| COUP@2016-10-06 | COUP | -0.451% | -14.6% | 88 |
| BGG@2004-01-02 | BGG | -0.402% | -13.0% | 84 |
| LCI@2004-01-02 | LCI | 0.399% | 12.9% | 139 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.05632 | 124.5% | 7.0112% | 22.7% |  |
| 2014-12-05 | FRAN@2011-07-22 | FRAN | 0.18336 | 30.5% | 5.5991% | 18.1% |  |
| 2017-03-14 | PETX@2013-06-27 | PETX | -0.21667 | -23.5% | 5.0816% | 16.5% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.08312 | -54.4% | 4.5224% | 14.7% |  |
| 2021-12-07 | HQY@2014-07-31 | HQY | -0.14557 | -24.6% | 3.5808% | 11.6% |  |
| 2019-08-15 | BGG@2004-01-02 | BGG | 0.07808 | -44.5% | -3.4745% | -11.3% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | -0.05540 | -60.4% | 3.3446% | 10.8% |  |
| 2020-03-17 | GIII@2004-01-02 | GIII | 0.10612 | -30.6% | -3.2490% | -10.5% |  |
| 2020-03-19 | HOME@2016-08-04 | HOME | -0.08586 | 37.8% | -3.2487% | -10.5% |  |
| 2020-03-18 | AIR@2004-01-02 | AIR | 0.09395 | -33.8% | -3.1711% | -10.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.06 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **68,770**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
