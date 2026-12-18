# r2_in10_buy_dip__fall_ctrl

IN10 control: the same falls without the purchase. Sessions where a universe name's Z(t - 10, t - 1) (industry-adjusted log return over the 10 sessions before t / (sigma63 sqrt 10)) first reaches -2 or below; DEC(min(-Z, 4) / 2, 20) (long the fallen names).

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.23 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 313% / 17% / 18% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.45 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 85% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.49 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 7.7% |
| cost-model cost a year | 2.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 0.33% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.29 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.29 |
| residual Sharpe after momentum and reversal | 0.23 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.33 |
| rank IC x 100 | 0.06 | -0.08 |
| IC t-stat | 0.45 | -0.65 |
| P&L t-stat, gross, unsmoothed | 1.49 | 0.98 |
| Sharpe, gross, best-net half-life | 0.40 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.12 |
| best-net half-life | 5 | 5 |
| style R² | 0.33 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.23** | -0.13 | 0.30 | 0.29 |
| unsmoothed (h0) | 0.47 | 0.23 | -0.13 | 0.30 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.24 | -0.07 | -0.06 | 0.03 | 0.16 | -0.38 | -0.32 | -0.10 | -0.12 | 0.19 | 0.28 | 0.22 | 0.22 | -0.06 | 0.33 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.47 | -0.67% | 1.54% | 12.2% |
| 2 | -0.16 | 0.44 | -0.36% | 1.14% | 9.0% |
| 5 | -0.13 | 0.40 | -0.29% | 0.97% | 7.7% |
| 10 | -0.18 | 0.27 | -0.43% | 0.81% | 6.5% |
| 20 | -0.25 | 0.12 | -0.63% | 0.67% | 5.3% |
| 40 | -0.37 | -0.07 | -0.99% | 0.55% | 4.4% |
| 60 | -0.43 | -0.17 | -1.24% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.04 | 0.05 | 0.06 | 0.07 | 0.10 | 0.05 | 0.03 | 0.02 | 0.05 | 0.07 | 0.13 | 0.16 | 0.16 | 0.20 | 0.18 | 0.13 | 0.14 | 0.21 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 0.38 | -0.66 | 0.38 | -0.66 | 0.56 | -0.18 |
| 2013 | -0.20 | -1.45 | -2.63 | -1.45 | -2.63 | -1.29 | -2.10 |
| 2014 | 0.22 | -1.17 | -1.93 | -1.17 | -1.93 | -0.85 | -1.39 |
| 2015 | -0.14 | -0.64 | -1.44 | -0.64 | -1.44 | -0.76 | -1.30 |
| 2016 | -0.64 | 1.35 | 0.38 | 1.35 | 0.38 | 0.99 | 0.36 |
| 2017 | 0.01 | 1.00 | -0.09 | 1.00 | -0.09 | 1.20 | 0.48 |
| 2018 | -0.25 | 0.84 | -0.31 | 0.84 | -0.31 | 0.05 | -0.72 |
| 2019 | -0.27 | 1.12 | 0.17 | 1.12 | 0.17 | 1.05 | 0.42 |
| 2020 | 0.90 | 1.27 | 0.84 | 1.27 | 0.84 | 0.82 | 0.53 |
| 2021 | 0.36 | 1.27 | 0.54 | 1.27 | 0.54 | 1.68 | 1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: 313% of the gross P&L (17% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.30% against 1.12%).
- Against the market: long side 0.78% a year (Sharpe 0.35), short side 0.35% (Sharpe 0.34; positive = its names lagged the market); long share 69%. Raw: long 8.64%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.22% | 0.20 | 0.34 |
| mid | 21% | 0.24% | 0.20 | 0.34 |
| high | 59% | 0.66% | 0.61 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATRA@2014-10-16 | ATRA | 0.074% | 6.6% | 1574 |
| EVH@2015-06-05 | EVH | 0.058% | 5.1% | 1300 |
| KPTI@2013-11-06 | KPTI | -0.052% | -4.6% | 1699 |
| PCG@2004-01-02 | PCG | 0.047% | 4.1% | 2517 |
| SOLR@2008-07-24 |  | -0.044% | -3.9% | 506 |
| ESPR@2013-06-26 | ESPR | 0.044% | 3.9% | 1762 |
| CCXI@2012-02-08 | CCXI | -0.043% | -3.8% | 483 |
| PCR@2004-01-02 | TPC | 0.039% | 3.4% | 2517 |
| SGMO@2004-01-02 | SGMO | 0.039% | 3.4% | 1890 |
| HRTX@2014-01-23 | HRTX | 0.036% | 3.2% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00526 | -61.9% | -0.3256% | -2.9% |  |
| 2020-06-25 | FTCH@2018-09-21 | FTCH | 0.01312 | 19.4% | 0.2541% | 2.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00233 | -87.3% | -0.2031% | -1.8% | yes |
| 2020-07-28 | LRW@2004-01-02 | TBI | 0.00821 | 23.3% | 0.1915% | 1.7% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00310 | -60.0% | -0.1860% | -1.7% |  |
| 2020-07-29 | ALEC@2019-02-07 | ALEC | 0.00783 | -23.6% | -0.1845% | -1.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00242 | 74.6% | 0.1808% | 1.6% |  |
| 2020-06-11 | RETA@2016-05-26 | RETA | 0.00634 | 28.1% | 0.1779% | 1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00102 | 170.8% | 0.1737% | 1.5% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | 0.00276 | 62.4% | 0.1722% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.10 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **40,546**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
