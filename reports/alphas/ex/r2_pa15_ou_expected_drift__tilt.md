# r2_pa15_ou_expected_drift__tilt

The distance (m - X) / sigma_e weighted 0.5 to 1.5 by the cross-sectional rank of the own in-window speed 1 - b.

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.36** |
| Sharpe, gross, unsmoothed | 1.36 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.06 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.45 / 1.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.18 |
| IC t-stat (Newey-West, 10 lags) | 3.35 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 3.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.74 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.52% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.36 | 1.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.36 | 1.05 |
| residual Sharpe after momentum and reversal | 1.06 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 1.45 | 1.14 |
| rank IC x 100 | 0.24 | 0.23 |
| IC t-stat | 3.35 | 3.04 |
| P&L t-stat, gross, unsmoothed | 3.18 | 2.70 |
| Sharpe, gross, best-net half-life | 1.02 | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.36 | **1.06** | 0.05 | 0.27 | 0.43 |
| unsmoothed (h0) | 1.36 | 1.06 | 0.05 | 0.27 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.17 | 0.07 | -0.05 | 0.01 | 0.24 | -0.07 | -0.19 | 0.09 | -0.23 | 0.01 | 0.02 | 0.01 | -0.04 | 0.00 | 0.14 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.74 | 1.36 | -2.70% | 4.57% | 36.3% |
| 2 | -0.43 | 1.21 | -0.59% | 2.00% | 15.9% |
| 5 | -0.05 | 1.16 | -0.07% | 1.37% | 10.9% |
| 10 | 0.27 | 1.24 | 0.36% | 1.06% | 8.4% |
| 20 | 0.34 | 1.16 | 0.46% | 0.85% | 6.7% |
| 40 | 0.39 | 1.09 | 0.54% | 0.69% | 5.5% |
| 60 | 0.40 | 1.02 | 0.54% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.22 | 0.25 | 0.25 | 0.22 | 0.22 | 0.20 | 0.17 | 0.17 | 0.15 | 0.14 | 0.10 | 0.08 | 0.07 | 0.08 | 0.09 | 0.10 | 0.08 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 3.67 | -1.42 | 3.67 | -1.42 | 2.06 | 1.26 |
| 2013 | 0.10 | 1.11 | -4.47 | 1.11 | -4.47 | 0.85 | -0.13 |
| 2014 | 0.25 | 1.32 | -3.22 | 1.32 | -3.22 | 1.91 | 1.12 |
| 2015 | 0.35 | 1.50 | -3.00 | 1.50 | -3.00 | 0.50 | -0.22 |
| 2016 | 0.26 | 0.15 | -3.96 | 0.15 | -3.96 | 1.48 | 0.75 |
| 2017 | 0.05 | -0.50 | -5.10 | -0.50 | -5.10 | -0.02 | -0.83 |
| 2018 | 0.13 | 1.69 | -2.96 | 1.69 | -2.96 | 0.30 | -0.48 |
| 2019 | 0.09 | 0.56 | -3.02 | 0.56 | -3.02 | 0.54 | -0.17 |
| 2020 | 0.20 | 2.17 | 0.67 | 2.17 | 0.67 | 1.09 | 0.73 |
| 2021 | 0.51 | 2.27 | -0.36 | 2.27 | -0.36 | 1.90 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.36

- Top 1% of name-days: 39% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.45 (return a year 2.24% against 2.12%).
- Against the market: long side 0.85% a year (Sharpe 1.05), short side 1.27% (Sharpe 1.42; positive = its names lagged the market); long share 40%. Raw: long 8.73%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.53% | 0.69 | 0.33 |
| mid | 45% | 0.96% | 1.12 | 0.33 |
| high | 30% | 0.63% | 0.87 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CAKE@2004-01-02 | CAKE | 0.033% | 1.5% | 2479 |
| MSTR@2004-01-02 | MSTR | 0.030% | 1.4% | 2417 |
| AVII@2004-01-02 | SRPT | -0.029% | -1.4% | 2162 |
| MOH@2004-01-02 | MOH | 0.028% | 1.3% | 2401 |
| CLB@2004-01-02 | CLB | -0.025% | -1.2% | 2406 |
| NVAX@2004-01-02 | NVAX | 0.025% | 1.2% | 704 |
| LE@2014-04-07 | LE | 0.024% | 1.1% | 1538 |
| FARO@2004-01-02 | FARO | 0.024% | 1.1% | 2446 |
| BLUE@2013-06-19 | BLUE | -0.024% | -1.1% | 1717 |
| OFG@2004-01-02 | OFG | -0.023% | -1.1% | 2401 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00100 | 145.0% | 0.1445% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00102 | 130.4% | -0.1326% | -0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00110 | 109.7% | -0.1203% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00106 | 112.4% | 0.1190% | 0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00119 | 99.8% | 0.1188% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00091 | 121.7% | 0.1111% | 0.5% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00158 | 66.2% | -0.1044% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00109 | 95.1% | -0.1038% | -0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00128 | 81.1% | -0.1037% | -0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00096 | 108.0% | -0.1034% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.37 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **28,688**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
