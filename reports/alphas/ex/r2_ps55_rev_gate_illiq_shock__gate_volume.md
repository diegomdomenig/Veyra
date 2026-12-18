# r2_ps55_rev_gate_illiq_shock__gate_volume

-Z_3 * 2 R(-av_5): the volume gate term alone.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.79 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.54 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 11% / -1% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.95 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.75 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.43 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -2.15 |
| annual return, net of 5 bps | -1.06% |
| daily turnover | 11.7% |
| cost-model cost a year | 4.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.57 |
| residual Sharpe after momentum and reversal | 0.79 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.52 |
| rank IC x 100 | 0.09 | 0.09 |
| IC t-stat | 1.95 | 1.62 |
| P&L t-stat, gross, unsmoothed | 1.75 | 1.66 |
| Sharpe, gross, best-net half-life | 0.38 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 | -0.57 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.79** | -0.01 | -0.07 | 0.05 |
| unsmoothed (h0) | 0.59 | 0.79 | -0.01 | -0.07 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.14 | 0.23 | -0.04 | -0.04 | -0.02 | 0.35 | 0.13 | 0.01 | 0.16 | -0.11 | -0.13 | -0.19 | -0.11 | 0.06 | 0.23 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.43 | 0.59 | -9.80% | 10.23% | 81.2% |
| 2 | -5.09 | 0.13 | -6.31% | 6.22% | 49.4% |
| 5 | -3.63 | -0.12 | -4.73% | 4.33% | 34.3% |
| 10 | -2.69 | -0.18 | -3.68% | 3.18% | 25.2% |
| 20 | -1.78 | -0.04 | -2.63% | 2.32% | 18.4% |
| 40 | -0.97 | 0.23 | -1.59% | 1.72% | 13.7% |
| 60 | -0.60 | 0.38 | -1.06% | 1.48% | 11.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | -0.06 | -0.09 | -0.11 | -0.05 | -0.08 | -0.14 | -0.04 | -0.10 | -0.04 | -0.05 | -0.00 | -0.05 | -0.08 | -0.08 | -0.04 | -0.07 | -0.09 | -0.10 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.72 | -10.15 | 0.72 | -10.15 | 0.67 | -0.29 |
| 2013 | 0.13 | 1.71 | -11.09 | 1.71 | -11.09 | 0.58 | -0.84 |
| 2014 | 0.16 | 0.77 | -9.30 | 0.77 | -9.30 | 1.69 | 0.85 |
| 2015 | 0.16 | 0.40 | -9.37 | 0.40 | -9.37 | -0.31 | -1.46 |
| 2016 | 0.20 | 0.19 | -8.95 | 0.19 | -8.95 | 1.94 | 0.77 |
| 2017 | 0.18 | 1.65 | -10.11 | 1.65 | -10.11 | -0.14 | -1.35 |
| 2018 | -0.30 | -1.90 | -12.98 | -1.90 | -12.98 | 1.39 | 0.25 |
| 2019 | 0.03 | 1.08 | -9.80 | 1.08 | -9.80 | -0.89 | -2.04 |
| 2020 | 0.09 | 0.75 | -5.10 | 0.75 | -5.10 | -0.59 | -1.37 |
| 2021 | 0.03 | 0.74 | -5.88 | 0.74 | -5.88 | -0.09 | -0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: 14% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.60% against 0.68%).
- Against the market: long side 0.46% a year (Sharpe 0.64), short side 0.22% (Sharpe 0.32; positive = its names lagged the market); long share 68%. Raw: long 8.34%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.19% | 0.25 | 0.34 |
| mid | 34% | 0.23% | 0.32 | 0.34 |
| high | 38% | 0.26% | 0.39 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.038% | -5.5% | 1595 |
| BCEI@2011-12-15 |  | 0.037% | 5.4% | 1572 |
| AVII@2004-01-02 | SRPT | 0.029% | 4.3% | 2327 |
| CHEF@2011-07-28 | CHEF | -0.029% | -4.3% | 796 |
| FRGIV@2012-04-26 | FRGI | -0.029% | -4.2% | 1700 |
| ARWR@2004-09-03 | ARWR | -0.028% | -4.1% | 1429 |
| SGMS@2004-01-02 | SGMS | 0.026% | 3.9% | 2517 |
| SIG@2004-11-16 | SIG | -0.026% | -3.8% | 2517 |
| DDS@2004-01-02 | DDS | 0.025% | 3.7% | 2517 |
| FOSL@2004-01-02 | FOSL | 0.025% | 3.6% | 2053 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00078 | 281.1% | 0.2187% | 3.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1787% | -2.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00114 | 146.0% | 0.1667% | 2.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00097 | 140.1% | -0.1357% | -2.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00104 | 121.7% | -0.1269% | -1.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00061 | 199.7% | 0.1221% | 1.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00070 | 170.8% | -0.1198% | -1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00071 | 168.1% | 0.1186% | 1.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00093 | 120.1% | -0.1113% | -1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00085 | 130.0% | -0.1107% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.06 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **56,912**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
