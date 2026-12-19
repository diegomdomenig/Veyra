# r2_nw39_channel_reaction_drift__ctrl_short

Control (any move): -1 on every name with a FOC article in one of the eight signed groups, decayed over rows k+1 .. k+10, against every other name at 0.

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.26 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.46 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -462% / 19% / -165% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 2.06 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.80 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.97 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.86% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / -0.13% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.29 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.26 | 0.24 |
| residual Sharpe after momentum and reversal | 0.26 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.41 |
| rank IC x 100 | 0.27 | 0.14 |
| IC t-stat | 2.06 | 1.25 |
| P&L t-stat, gross, unsmoothed | 0.80 | 0.76 |
| Sharpe, gross, best-net half-life | -0.04 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.22 |
| best-net half-life | 40 | 40 |
| style R² | 0.24 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.30 | **0.26** | 0.03 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.26 | 0.26 | 0.03 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.03 | -0.17 | 0.23 | -0.27 | -0.22 | 0.07 | -0.07 | 0.01 | 0.13 | 0.01 | 0.07 | 0.24 | 0.09 | -0.05 | 0.24 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.56 | 0.26 | -2.80% | 3.02% | 23.9% |
| 2 | -0.97 | 0.30 | -1.66% | 1.91% | 15.2% |
| 5 | -0.71 | 0.24 | -1.21% | 1.36% | 10.8% |
| 10 | -0.53 | 0.18 | -0.93% | 0.99% | 7.9% |
| 20 | -0.45 | 0.07 | -0.83% | 0.71% | 5.6% |
| 40 | -0.44 | -0.04 | -0.86% | 0.52% | 4.1% |
| 60 | -0.47 | -0.13 | -0.96% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.25 | 0.21 | 0.17 | 0.14 | 0.13 | 0.14 | 0.16 | 0.14 | 0.12 | 0.08 | 0.07 | 0.13 | 0.14 | 0.16 | 0.18 | 0.22 | 0.27 | 0.23 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.50 | -1.00 | 0.51 | -1.64 | -0.16 | -0.60 |
| 2013 | -0.39 | -1.48 | -3.19 | -1.21 | -3.66 | -2.72 | -3.23 |
| 2014 | 0.53 | -0.16 | -1.76 | 0.12 | -2.32 | -0.82 | -1.28 |
| 2015 | 0.34 | 1.36 | -0.12 | 0.98 | -1.18 | -0.50 | -0.99 |
| 2016 | -0.40 | 0.86 | -0.40 | 1.61 | -0.28 | 1.37 | 1.01 |
| 2017 | 0.75 | 0.20 | -1.32 | 0.67 | -1.33 | 0.56 | 0.11 |
| 2018 | 0.72 | 0.75 | -0.59 | 0.41 | -1.43 | 1.22 | 0.78 |
| 2019 | 0.59 | -0.67 | -1.87 | -0.89 | -2.60 | 0.02 | -0.41 |
| 2020 | 0.77 | 0.08 | -0.94 | -0.78 | -2.16 | -0.44 | -0.80 |
| 2021 | -0.37 | 1.01 | 0.14 | 0.99 | -0.26 | 0.18 | -0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.30

- Top 1% of name-days: -462% of the gross P&L (19% of the absolute contributions); top 10 names: -165%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.74% against 0.51%).
- Against the market: long side 0.01% a year (Sharpe 0.01), short side 0.51% (Sharpe 0.26; positive = its names lagged the market); long share 1%. Raw: long 7.87%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -92% | -0.47% | -0.49 | 0.22 |
| mid | 171% | 0.86% | 0.83 | 0.30 |
| high | 21% | 0.11% | 0.10 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.196% | -38.8% | 2517 |
| AAPL@2004-01-02 | AAPL | -0.103% | -20.5% | 2517 |
| GME@2004-01-02 | GME | -0.078% | -15.5% | 2285 |
| FB@2012-05-18 | FB | -0.077% | -15.3% | 2162 |
| MRNA@2018-12-07 | MRNA | -0.072% | -14.3% | 525 |
| ICPT@2012-10-11 | ICPT | -0.070% | -13.9% | 2014 |
| OSTK@2004-01-02 | OSTK | -0.062% | -12.4% | 2181 |
| GEB@2004-01-02 | INO | -0.060% | -11.8% | 1305 |
| NVAX@2004-01-02 | NVAX | -0.059% | -11.8% | 985 |
| NFLX@2004-01-02 | NFLX | -0.057% | -11.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00183 | 281.1% | -0.5144% | -10.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00254 | 193.5% | -0.4917% | -9.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00291 | 130.4% | -0.3793% | -7.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00370 | 87.0% | -0.3218% | -6.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00278 | 103.9% | -0.2884% | -5.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00275 | 103.9% | -0.2858% | -5.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00093 | 295.4% | 0.2758% | 5.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00193 | 134.8% | -0.2607% | -5.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00262 | 95.2% | -0.2497% | -4.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00197 | 121.7% | -0.2392% | -4.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: -593% of the gross P&L (21% of the absolute contributions); top 10 names: -177%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.74% against 0.46%).
- Against the market: long side 0.07% a year (Sharpe 0.05), short side 0.40% (Sharpe 0.19; positive = its names lagged the market); long share 14%. Raw: long 7.93%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -101% | -0.47% | -0.47 | 0.22 |
| mid | 186% | 0.86% | 0.77 | 0.30 |
| high | 15% | 0.07% | 0.06 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.177% | -38.2% | 2517 |
| AAPL@2004-01-02 | AAPL | -0.097% | -20.9% | 2517 |
| FB@2012-05-18 | FB | -0.088% | -19.0% | 2162 |
| IMMU@2004-01-02 |  | -0.081% | -17.5% | 926 |
| GME@2004-01-02 | GME | -0.077% | -16.6% | 2285 |
| GEB@2004-01-02 | INO | -0.066% | -14.3% | 1305 |
| MRNA@2018-12-07 | MRNA | -0.061% | -13.3% | 525 |
| FLGT@2016-09-29 | FLGT | -0.058% | -12.5% | 442 |
| ALNY@2004-05-28 | ALNY | -0.056% | -12.2% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.056% | -12.1% | 2181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.00372 | 124.5% | -0.4636% | -10.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00160 | 281.1% | -0.4489% | -9.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00200 | 193.5% | -0.3861% | -8.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00254 | 134.8% | -0.3429% | -7.4% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00408 | 83.4% | -0.3399% | -7.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00369 | 87.0% | -0.3213% | -6.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00238 | 130.4% | -0.3100% | -6.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00346 | 85.8% | -0.2967% | -6.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00284 | 99.8% | -0.2833% | -6.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00224 | 121.7% | -0.2726% | -5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.08 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **75,714**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
