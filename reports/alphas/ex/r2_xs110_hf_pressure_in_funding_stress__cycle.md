# r2_xs110_hf_pressure_in_funding_stress__cycle

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; (c) and (d) together: -rk(C) while S > 1, +rk(C) in the rebound window.

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.79 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.68 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 12% / 10% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.20 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.33% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.81 |
| best-gross half-life | 2 | 60 |
| Sharpe, gross, unsmoothed | 0.56 | 0.43 |
| residual Sharpe after momentum and reversal | 0.79 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.83 |
| rank IC x 100 | 0.04 | 0.04 |
| IC t-stat | 0.20 | 0.23 |
| P&L t-stat, gross, unsmoothed | 1.40 | 1.11 |
| Sharpe, gross, best-net half-life | 0.65 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.51 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.67 | **0.79** | 0.01 | -0.06 | 0.02 |
| unsmoothed (h0) | 0.56 | 0.60 | 0.01 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | 0.09 | 0.09 | -0.07 | 0.06 | 0.28 | -0.15 | 0.28 | 0.09 | -0.33 | -0.13 | -0.16 | -0.01 | 0.22 | 0.23 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.56 | -0.60% | 1.23% | 9.8% |
| 2 | -0.06 | 0.67 | -0.09% | 0.92% | 7.3% |
| 5 | -0.03 | 0.62 | -0.04% | 0.85% | 6.7% |
| 10 | -0.03 | 0.54 | -0.05% | 0.77% | 6.1% |
| 20 | -0.04 | 0.48 | -0.07% | 0.70% | 5.6% |
| 40 | 0.16 | 0.52 | 0.30% | 0.46% | 3.6% |
| 60 | 0.31 | 0.65 | 0.53% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.22 | 0.22 | 0.11 | 0.10 | 0.13 | 0.13 | 0.05 | 0.04 | 0.02 | 0.12 | 0.11 | 0.08 | 0.01 | -0.02 | -0.02 | -0.12 | -0.12 | 0.00 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.37 | n/a | n/a | n/a | n/a | -0.37 | -0.67 |
| 2013 | -0.21 | 1.58 | -0.61 | 1.14 | -1.23 | 1.18 | 0.51 |
| 2014 | 0.25 | 2.14 | 0.66 | 1.41 | -0.74 | 3.05 | 2.64 |
| 2015 | -0.40 | 0.50 | -0.90 | -0.60 | -2.13 | 1.71 | 1.28 |
| 2016 | 0.42 | 1.89 | 1.16 | 1.07 | 0.21 | -1.59 | -1.98 |
| 2017 | -0.26 | -0.49 | -1.39 | -0.71 | -2.03 | 1.63 | 1.29 |
| 2018 | -0.49 | -1.37 | -2.03 | -1.34 | -2.81 | -1.95 | -2.40 |
| 2019 | 0.25 | 1.06 | 0.30 | 1.43 | 0.47 | 1.83 | 1.49 |
| 2020 | 1.49 | 0.99 | 0.71 | 2.31 | 1.96 | 0.34 | 0.09 |
| 2021 | 0.41 | 0.62 | 0.22 | -0.34 | -0.95 | 1.34 | 1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.67

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 0.93% against 0.93%).
- Against the market: long side 0.55% a year (Sharpe 0.69), short side 0.38% (Sharpe 0.53; positive = its names lagged the market); long share 59%. Raw: long 5.36%, short -4.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.32% | 0.46 | 0.14 |
| mid | 41% | 0.38% | 0.62 | 0.14 |
| high | 25% | 0.23% | 0.35 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPR@2006-11-21 | SPR | 0.028% | 3.0% | 1039 |
| PTCT@2013-06-20 | PTCT | 0.023% | 2.5% | 818 |
| AA@2004-01-02 | HWM | 0.023% | 2.5% | 1039 |
| OSTK@2004-01-02 | OSTK | -0.022% | -2.4% | 899 |
| YELL@2004-01-02 | YRCW | 0.022% | 2.3% | 757 |
| NLNK@2011-11-11 | NLNK | 0.021% | 2.2% | 551 |
| AMC@2013-12-18 | AMC | -0.020% | -2.2% | 677 |
| LL@2007-11-09 | LL | -0.020% | -2.1% | 956 |
| AGS@2018-01-26 | AGS | 0.020% | 2.1% | 101 |
| JUNO@2014-12-19 |  | 0.018% | 2.0% | 241 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-14 | PCG@2004-01-02 | PCG | -0.00320 | -52.4% | 0.1677% | 1.8% |  |
| 2019-01-14 | DMN@2004-01-02 | PYX | -0.02358 | -6.3% | 0.1495% | 1.6% |  |
| 2015-02-03 | WLH@2013-05-16 | WLH | -0.02449 | 4.7% | -0.1152% | -1.2% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.00142 | -73.9% | -0.1046% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00059 | 170.8% | 0.1010% | 1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00077 | 130.0% | -0.1008% | -1.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00109 | 88.3% | 0.0965% | 1.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00103 | -87.3% | -0.0896% | -1.0% | yes |
| 2015-01-08 | RGLS@2012-10-04 | RGLS | 0.00594 | 15.0% | 0.0890% | 1.0% |  |
| 2018-06-05 | TXMD@2013-04-23 | TXMD | -0.00642 | 13.2% | -0.0849% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: 77% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 0.72% against 0.71%).
- Against the market: long side 0.40% a year (Sharpe 0.55), short side 0.31% (Sharpe 0.47; positive = its names lagged the market); long share 57%. Raw: long 5.13%, short -4.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.18% | 0.28 | 0.12 |
| mid | 52% | 0.37% | 0.63 | 0.12 |
| high | 22% | 0.16% | 0.26 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPR@2006-11-21 | SPR | 0.024% | 3.4% | 882 |
| NLNK@2011-11-11 | NLNK | 0.022% | 3.2% | 479 |
| AMC@2013-12-18 | AMC | -0.020% | -2.8% | 574 |
| OSTK@2004-01-02 | OSTK | -0.020% | -2.8% | 761 |
| YELL@2004-01-02 | YRCW | 0.019% | 2.6% | 648 |
| LPLA@2010-11-18 | LPLA | 0.017% | 2.4% | 882 |
| JUNO@2014-12-19 |  | 0.016% | 2.2% | 208 |
| AA@2004-01-02 | HWM | 0.016% | 2.2% | 882 |
| ITMN@2004-01-02 | ITMN | 0.016% | 2.2% | 184 |
| NNBR@2004-02-06 | NNBR | -0.016% | -2.2% | 500 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00124 | 88.3% | -0.1096% | -1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00074 | 130.0% | -0.0959% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00053 | 170.8% | 0.0898% | 1.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00103 | -87.3% | -0.0896% | -1.3% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00087 | 92.4% | -0.0808% | -1.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00079 | 99.8% | -0.0788% | -1.1% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | 0.00136 | 55.9% | 0.0759% | 1.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00093 | -81.2% | 0.0753% | 1.1% | yes |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00104 | -72.0% | -0.0745% | -1.0% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00111 | 66.2% | 0.0734% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.23 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **72,634**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
