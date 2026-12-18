# r2_pr2_lowrisk_short_leg_kink__p4

Smooth convex form: minus the iv63 percentile to the 4th, z-scored.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.57 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -192% / 14% / -16% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 4.21 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 4.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.67 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.64% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.14% / 0.01% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.50.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | -0.02 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.51 | -0.04 |
| residual Sharpe after momentum and reversal | 0.47 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.08 |
| rank IC x 100 | 0.48 | 0.99 |
| IC t-stat | 4.21 | 4.47 |
| P&L t-stat, gross, unsmoothed | 1.67 | -0.11 |
| Sharpe, gross, best-net half-life | 0.51 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.89 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.47** | -0.05 | 0.07 | 0.02 |
| unsmoothed (h0) | 0.51 | 0.47 | -0.05 | 0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.06 | -0.51 | 0.13 | 0.00 | -0.42 | -0.20 | -0.01 | -0.07 | 0.10 | 0.15 | 0.19 | 0.38 | 0.23 | -0.26 | 0.52 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.51 | -0.12% | 1.07% | 8.5% |
| 2 | 0.13 | 0.51 | 0.31% | 0.64% | 5.1% |
| 5 | 0.17 | 0.49 | 0.39% | 0.51% | 4.1% |
| 10 | 0.18 | 0.48 | 0.44% | 0.44% | 3.5% |
| 20 | 0.21 | 0.48 | 0.50% | 0.39% | 3.1% |
| 40 | 0.25 | 0.50 | 0.60% | 0.35% | 2.8% |
| 60 | 0.26 | 0.51 | 0.64% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.48 | 0.47 | 0.46 | 0.47 | 0.49 | 0.48 | 0.48 | 0.47 | 0.46 | 0.45 | 0.45 | 0.43 | 0.43 | 0.43 | 0.44 | 0.43 | 0.42 | 0.42 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.61 | 1.17 | 0.33 | 1.17 | 0.33 | 0.99 | 0.60 |
| 2013 | 0.46 | 0.47 | -0.37 | 0.47 | -0.37 | 0.57 | 0.21 |
| 2014 | 0.15 | 0.14 | -0.69 | 0.14 | -0.69 | 0.96 | 0.64 |
| 2015 | 0.39 | 1.35 | 0.69 | 1.35 | 0.69 | 1.23 | 0.96 |
| 2016 | 0.76 | 0.19 | -0.37 | 0.19 | -0.37 | 0.80 | 0.54 |
| 2017 | 0.35 | -0.27 | -0.93 | -0.27 | -0.93 | 0.20 | -0.08 |
| 2018 | 0.33 | 0.86 | 0.02 | 0.86 | 0.02 | 0.41 | 0.09 |
| 2019 | 0.76 | 0.91 | 0.34 | 0.91 | 0.34 | 0.30 | 0.06 |
| 2020 | -0.02 | -0.55 | -0.92 | -0.55 | -0.92 | -1.00 | -1.19 |
| 2021 | 1.06 | 1.54 | 1.18 | 1.54 | 1.18 | 1.65 | 1.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: -192% of the gross P&L (14% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.35% against 1.21%).
- Against the market: long side 1.18% a year (Sharpe 0.94), short side -0.06% (Sharpe -0.04; positive = its names lagged the market); long share 105%. Raw: long 9.06%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 0.90% | 0.72 | 0.33 |
| mid | 36% | 0.43% | 0.39 | 0.34 |
| high | -11% | -0.13% | -0.12 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.062% | -5.1% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.056% | -4.6% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.055% | 4.5% | 985 |
| CVNA@2017-04-28 | CVNA | -0.050% | -4.2% | 857 |
| APA@2004-01-02 | APA | 0.046% | 3.8% | 2496 |
| W@2014-10-02 | W | -0.044% | -3.6% | 1528 |
| SM@2004-01-02 | SM | -0.043% | -3.6% | 2307 |
| ERI@2014-09-22 | CZR | -0.043% | -3.5% | 1131 |
| SGMS@2004-01-02 | SGMS | -0.039% | -3.2% | 2517 |
| PAYC@2014-04-15 | PAYC | 0.036% | 3.0% | 1655 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00118 | 151.2% | -0.1785% | -1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00104 | 168.1% | -0.1751% | -1.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00153 | 112.2% | 0.1714% | 1.4% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.00439 | 37.5% | 0.1644% | 1.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00090 | 172.2% | -0.1559% | -1.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00146 | 103.9% | 0.1512% | 1.3% |  |
| 2020-03-09 | APA@2004-01-02 | APA | -0.00274 | -53.9% | 0.1478% | 1.2% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00233 | 60.8% | -0.1415% | -1.2% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | 0.00266 | 52.8% | 0.1403% | 1.2% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00155 | 89.7% | 0.1392% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.80 | 0.62 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **8,416**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
