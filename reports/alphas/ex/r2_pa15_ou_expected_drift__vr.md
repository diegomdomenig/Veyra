# r2_pa15_ou_expected_drift__vr

The distance weighted 0.5 to 1.5 by the rank of a slower speed estimate: 1 - the 252-session variance ratio VR(5) of e^pca.

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.13** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.77 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.21 / 1.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 11% / 1% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 2.82 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.66 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.05 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.40% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.85 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.13 | 0.85 |
| residual Sharpe after momentum and reversal | 0.77 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 1.21 | 0.92 |
| rank IC x 100 | 0.20 | 0.19 |
| IC t-stat | 2.82 | 2.55 |
| P&L t-stat, gross, unsmoothed | 2.66 | 2.21 |
| Sharpe, gross, best-net half-life | 0.80 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.16 |
| best-net half-life | 40 | 40 |
| style R² | 0.12 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.13 | **0.77** | 0.05 | 0.24 | 0.40 |
| unsmoothed (h0) | 1.13 | 0.77 | 0.05 | 0.24 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.16 | 0.05 | -0.05 | 0.02 | 0.21 | -0.02 | -0.24 | 0.10 | -0.18 | -0.00 | 0.02 | 0.02 | -0.04 | 0.03 | 0.12 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.05 | 1.13 | -3.05% | 4.49% | 35.6% |
| 2 | -0.73 | 0.94 | -0.96% | 1.95% | 15.5% |
| 5 | -0.36 | 0.89 | -0.45% | 1.34% | 10.6% |
| 10 | -0.03 | 0.98 | -0.04% | 1.05% | 8.3% |
| 20 | 0.05 | 0.89 | 0.06% | 0.84% | 6.6% |
| 40 | 0.07 | 0.80 | 0.09% | 0.67% | 5.4% |
| 60 | 0.04 | 0.71 | 0.06% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.18 | 0.21 | 0.20 | 0.17 | 0.17 | 0.15 | 0.13 | 0.14 | 0.13 | 0.12 | 0.09 | 0.06 | 0.06 | 0.07 | 0.10 | 0.11 | 0.08 | 0.07 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 3.24 | -1.89 | 3.24 | -1.89 | 2.22 | 1.29 |
| 2013 | 0.08 | 0.92 | -4.76 | 0.92 | -4.76 | -0.20 | -1.29 |
| 2014 | 0.32 | 1.77 | -2.97 | 1.77 | -2.97 | 1.20 | 0.22 |
| 2015 | 0.27 | 0.96 | -3.60 | 0.96 | -3.60 | -0.90 | -1.73 |
| 2016 | 0.12 | -0.59 | -4.80 | -0.59 | -4.80 | 1.31 | 0.50 |
| 2017 | -0.04 | -0.90 | -5.52 | -0.90 | -5.52 | -0.28 | -1.24 |
| 2018 | 0.12 | 1.35 | -3.30 | 1.35 | -3.30 | 0.24 | -0.68 |
| 2019 | -0.03 | -0.02 | -3.55 | -0.02 | -3.55 | -0.42 | -1.15 |
| 2020 | 0.19 | 2.24 | 0.70 | 2.24 | 0.70 | 1.16 | 0.76 |
| 2021 | 0.47 | 1.95 | -0.90 | 1.95 | -0.90 | 3.26 | 2.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.13

- Top 1% of name-days: 38% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 1.78% against 1.69%).
- Against the market: long side 0.70% a year (Sharpe 0.83), short side 1.00% (Sharpe 1.01; positive = its names lagged the market); long share 41%. Raw: long 8.58%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.37% | 0.51 | 0.32 |
| mid | 42% | 0.70% | 0.87 | 0.33 |
| high | 36% | 0.61% | 0.86 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CAKE@2004-01-02 | CAKE | 0.035% | 2.1% | 2479 |
| AVII@2004-01-02 | SRPT | -0.031% | -1.8% | 2010 |
| MSTR@2004-01-02 | MSTR | 0.030% | 1.8% | 2417 |
| FARO@2004-01-02 | FARO | 0.028% | 1.7% | 2446 |
| OKE@2004-01-02 | OKE | -0.025% | -1.5% | 2338 |
| MOH@2004-01-02 | MOH | 0.025% | 1.5% | 2401 |
| CLB@2004-01-02 | CLB | -0.025% | -1.5% | 2406 |
| KRO@2004-01-02 | KRO | -0.024% | -1.4% | 1685 |
| OFG@2004-01-02 | OFG | -0.023% | -1.4% | 2401 |
| LE@2014-04-07 | LE | 0.023% | 1.4% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00112 | 130.4% | -0.1466% | -0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00073 | 170.8% | 0.1241% | 0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00105 | 112.4% | 0.1184% | 0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00114 | 99.8% | 0.1134% | 0.7% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00167 | 66.2% | -0.1105% | -0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00090 | 121.7% | 0.1096% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00111 | 95.1% | -0.1057% | -0.6% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00128 | 81.1% | -0.1039% | -0.6% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00111 | 92.5% | 0.1022% | 0.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00123 | 83.0% | -0.1022% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.34 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **28,996**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
