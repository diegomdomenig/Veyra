# r2_pr20_semibeta_spread__mc_corr_mm_w504

As __mc_corr_mm over 504 sessions.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.06** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.17 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.00 / 0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 147% / 12% / 159% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.30 |
| IC t-stat (Newey-West, 10 lags) | -0.95 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.19 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.03% / 0.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.61.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.01 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.06 | -0.01 |
| residual Sharpe after momentum and reversal | 0.17 | -0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.00 | -0.09 |
| rank IC x 100 | -0.06 | -0.27 |
| IC t-stat | -0.95 | -2.72 |
| P&L t-stat, gross, unsmoothed | 0.19 | -0.03 |
| Sharpe, gross, best-net half-life | 0.05 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.23 |
| best-net half-life | 20 | 60 |
| style R² | 0.12 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.06 | **0.17** | -0.03 | -0.03 | 0.02 |
| unsmoothed (h0) | 0.06 | 0.17 | -0.03 | -0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.12 | -0.05 | -0.00 | 0.02 | 0.11 | -0.12 | 0.09 | 0.11 | 0.02 | -0.06 | -0.15 | -0.04 | -0.13 | 0.04 | 0.12 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.06 | -0.54% | 0.37% | 3.0% |
| 2 | -0.36 | 0.04 | -0.52% | 0.33% | 2.6% |
| 5 | -0.35 | 0.03 | -0.51% | 0.31% | 2.4% |
| 10 | -0.33 | 0.05 | -0.47% | 0.29% | 2.3% |
| 20 | -0.32 | 0.05 | -0.46% | 0.27% | 2.2% |
| 40 | -0.34 | 0.02 | -0.48% | 0.26% | 2.1% |
| 60 | -0.36 | -0.00 | -0.51% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.07 | -0.07 | -0.07 | -0.07 | -0.06 | -0.07 | -0.06 | -0.06 | -0.07 | -0.07 | -0.06 | -0.06 | -0.06 | -0.06 | -0.06 | -0.06 | -0.06 | -0.06 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 0.57 | 0.12 | 0.57 | 0.12 | 0.48 | 0.08 |
| 2013 | -0.06 | -1.00 | -1.48 | -1.00 | -1.48 | -0.92 | -1.34 |
| 2014 | 0.17 | 1.47 | 0.98 | 1.47 | 0.98 | 1.19 | 0.76 |
| 2015 | 0.00 | 1.24 | 0.78 | 1.24 | 0.78 | 0.96 | 0.57 |
| 2016 | -0.12 | -0.12 | -0.52 | -0.12 | -0.52 | 0.09 | -0.25 |
| 2017 | -0.40 | -1.74 | -2.24 | -1.74 | -2.24 | -1.53 | -1.94 |
| 2018 | 0.13 | 1.34 | 0.76 | 1.34 | 0.76 | 1.19 | 0.72 |
| 2019 | -0.36 | -1.57 | -2.09 | -1.57 | -2.09 | -1.34 | -1.78 |
| 2020 | 0.10 | 0.69 | 0.35 | 0.69 | 0.35 | 0.72 | 0.42 |
| 2021 | -0.42 | -0.72 | -1.06 | -0.72 | -1.06 | -0.73 | -1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.06

- Top 1% of name-days: 147% of the gross P&L (12% of the absolute contributions); top 10 names: 159%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.00% against 0.09%).
- Against the market: long side 0.00% a year (Sharpe 0.00), short side 0.11% (Sharpe 0.12; positive = its names lagged the market); long share 2%. Raw: long 7.84%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -114% | -0.10% | -0.12 | 0.34 |
| mid | 2% | 0.00% | 0.00 | 0.34 |
| high | 212% | 0.19% | 0.25 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.054% | 61.3% | 2475 |
| NVAX@2004-01-02 | NVAX | -0.052% | -59.1% | 985 |
| NFLX@2004-01-02 | NFLX | 0.043% | 48.6% | 2517 |
| KRA@2009-12-17 | KRA | -0.042% | -47.2% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.041% | 45.9% | 1913 |
| TDOC@2015-07-01 | TDOC | -0.034% | -39.0% | 1278 |
| ESPR@2013-06-26 | ESPR | 0.034% | 38.8% | 1762 |
| AVII@2004-01-02 | SRPT | 0.033% | 37.4% | 2328 |
| MOH@2004-01-02 | MOH | 0.032% | 36.4% | 2517 |
| GDOT@2010-07-22 | GDOT | 0.032% | 36.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00086 | 295.4% | 0.2553% | 28.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00152 | 168.1% | -0.2550% | -28.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00136 | 171.6% | -0.2341% | -26.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00153 | 124.5% | -0.1900% | -21.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00174 | 103.9% | -0.1809% | -20.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1784% | -20.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00136 | 130.0% | -0.1765% | -20.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00081 | 199.7% | -0.1610% | -18.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00069 | 230.9% | 0.1601% | 18.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00128 | 121.7% | -0.1562% | -17.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.03 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **11,832**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
