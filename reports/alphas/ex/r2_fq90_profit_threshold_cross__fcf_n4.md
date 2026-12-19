# r2_fq90_profit_threshold_cross__fcf_n4

Free-cash-flow crossing, streak 4 (at least 3 observed).

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.90 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -6% / 36% / 5% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 2.07 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0071 / 3.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.21 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.66 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 1.82% |
| daily turnover | 4.9% |
| cost-model cost a year | 2.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.57% / 1.13% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.97 | 0.66 |
| residual Sharpe after momentum and reversal | 0.90 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.62 |
| rank IC x 100 | 0.30 | 0.22 |
| IC t-stat | 2.07 | 1.78 |
| P&L t-stat, gross, unsmoothed | 3.21 | 2.14 |
| Sharpe, gross, best-net half-life | 0.97 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 | 0.40 |
| best-net half-life | 0 | 0 |
| style R² | 0.21 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.97 | **0.90** | 0.24 | -0.01 | 0.15 |
| unsmoothed (h0) | 0.97 | 0.90 | 0.24 | -0.01 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.16 | 0.10 | -0.01 | -0.03 | 0.01 | 0.35 | -0.00 | 0.00 | 0.09 | -0.15 | -0.18 | -0.07 | -0.14 | 0.24 | 0.21 | 0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.66 | 0.97 | 1.82% | 0.62% | 4.9% |
| 2 | 0.47 | 0.74 | 1.27% | 0.50% | 4.0% |
| 5 | 0.33 | 0.59 | 0.89% | 0.45% | 3.6% |
| 10 | 0.20 | 0.46 | 0.53% | 0.42% | 3.3% |
| 20 | 0.07 | 0.32 | 0.19% | 0.38% | 3.1% |
| 40 | -0.06 | 0.20 | -0.13% | 0.35% | 2.8% |
| 60 | -0.13 | 0.13 | -0.30% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.29 | 0.26 | 0.24 | 0.22 | 0.20 | 0.18 | 0.16 | 0.16 | 0.14 | 0.12 | 0.13 | 0.11 | 0.11 | 0.10 | 0.08 | 0.08 | 0.06 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 2.25 | 1.85 | 2.25 | 1.85 | 2.25 | 1.85 |
| 2013 | 0.25 | 3.02 | 2.66 | 3.02 | 2.66 | 3.02 | 2.66 |
| 2014 | -0.28 | 2.50 | 2.08 | 2.50 | 2.08 | 2.50 | 2.08 |
| 2015 | 0.73 | 1.53 | 1.16 | 1.53 | 1.16 | 1.53 | 1.16 |
| 2016 | 0.72 | 0.33 | 0.00 | 0.33 | 0.00 | 0.33 | 0.00 |
| 2017 | -0.06 | 1.38 | 1.04 | 1.38 | 1.04 | 1.38 | 1.04 |
| 2018 | -0.08 | 1.01 | 0.62 | 1.01 | 0.62 | 1.01 | 0.62 |
| 2019 | 0.31 | 0.48 | 0.19 | 0.48 | 0.19 | 0.48 | 0.19 |
| 2020 | -0.09 | -0.63 | -0.85 | -0.63 | -0.85 | -0.63 | -0.85 |
| 2021 | 1.51 | 0.71 | 0.38 | 0.71 | 0.38 | 0.71 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.97

- Top 1% of name-days: -6% of the gross P&L (36% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 2.50% against 2.69%).
- Against the market: long side 1.57% a year (Sharpe 0.82), short side 1.13% (Sharpe 0.45; positive = its names lagged the market); long share 58%. Raw: long 9.43%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 1.51% | 0.84 | 0.38 |
| mid | 20% | 0.54% | 0.33 | 0.33 |
| high | 24% | 0.65% | 0.44 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | -0.179% | -6.6% | 943 |
| CDE@2004-01-02 | CDE | 0.117% | 4.4% | 1968 |
| AR@2013-10-10 | AR | 0.104% | 3.8% | 1467 |
| AMLN@2004-01-02 |  | 0.098% | 3.6% | 170 |
| FLGT@2016-09-29 | FLGT | -0.088% | -3.3% | 442 |
| Z@2011-07-20 | Z | 0.085% | 3.1% | 2391 |
| TWGP@2004-10-21 | TWGP | 0.084% | 3.1% | 462 |
| STRP@2013-08-01 |  | -0.083% | -3.1% | 565 |
| PBF@2012-12-13 | PBF | -0.083% | -3.1% | 1974 |
| TROX@2012-06-18 | TROX | 0.082% | 3.1% | 1658 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00625 | 81.1% | -0.5070% | -1.9% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.00732 | -67.2% | 0.4923% | 1.8% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | 0.00895 | 54.5% | 0.4875% | 1.8% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00841 | 55.4% | 0.4653% | 1.7% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00748 | -59.5% | 0.4454% | 1.7% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | -0.00740 | 59.8% | -0.4427% | -1.6% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00691 | 62.9% | 0.4350% | 1.6% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.00688 | -60.5% | 0.4166% | 1.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00457 | -87.3% | 0.3992% | 1.5% | yes |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00640 | 61.5% | -0.3934% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.31 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **91,331**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
