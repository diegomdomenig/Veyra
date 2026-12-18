# r2_ow46_press_levered_hf__neg

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; losing holders only in the numerator (variant c).

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.38 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.26 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -618% / 19% / -89% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.20 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.81 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.18 |
| Sharpe, net, traded one session later | -0.80 |
| Sharpe, net of the cost model ($100M) | -1.37 |
| annual return, net of 5 bps | -1.69% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.34% / -0.57% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.14 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.14 | 0.14 |
| residual Sharpe after momentum and reversal | 0.38 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.27 |
| rank IC x 100 | -0.02 | 0.23 |
| IC t-stat | -0.20 | 2.23 |
| P&L t-stat, gross, unsmoothed | 0.43 | 0.45 |
| Sharpe, gross, best-net half-life | -0.43 | -0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.81 | -0.62 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.14 | **0.38** | -0.09 | -0.14 | 0.07 |
| unsmoothed (h0) | 0.14 | 0.38 | -0.09 | -0.14 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | -0.23 | 0.03 | 0.02 | -0.22 | -0.10 | 0.20 | -0.19 | 0.09 | 0.21 | 0.10 | 0.22 | 0.08 | -0.25 | 0.19 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.18 | 0.14 | -7.83% | 7.93% | 62.9% |
| 2 | -1.53 | -0.07 | -3.63% | 3.20% | 25.4% |
| 5 | -1.19 | -0.23 | -2.69% | 1.92% | 15.3% |
| 10 | -1.05 | -0.34 | -2.27% | 1.28% | 10.2% |
| 20 | -0.95 | -0.42 | -1.99% | 0.87% | 6.9% |
| 40 | -0.85 | -0.43 | -1.76% | 0.62% | 4.9% |
| 60 | -0.81 | -0.43 | -1.69% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.10 | -0.23 | -0.14 | -0.20 | -0.23 | -0.22 | -0.10 | -0.14 | -0.14 | -0.02 | 0.04 | -0.10 | -0.05 | -0.07 | -0.07 | -0.09 | -0.03 | 0.00 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.89 | 0.17 | -4.80 | 0.17 | -4.80 | -0.88 | -1.54 |
| 2013 | -0.08 | -1.09 | -6.85 | -1.09 | -6.85 | -1.23 | -1.85 |
| 2014 | -0.29 | 0.50 | -3.97 | 0.50 | -3.97 | -0.46 | -0.92 |
| 2015 | 0.31 | 1.17 | -1.82 | 1.17 | -1.82 | 0.43 | -0.05 |
| 2016 | 0.31 | 0.82 | -1.75 | 0.82 | -1.75 | 0.66 | 0.35 |
| 2017 | -0.35 | -0.14 | -4.15 | -0.14 | -4.15 | -0.67 | -1.04 |
| 2018 | 0.29 | -0.08 | -4.11 | -0.08 | -4.11 | -0.55 | -0.93 |
| 2019 | 0.64 | 0.50 | -2.43 | 0.50 | -2.43 | -1.95 | -2.39 |
| 2020 | 0.41 | -0.64 | -3.29 | -0.64 | -3.29 | -0.94 | -1.25 |
| 2021 | -0.55 | -0.08 | -2.67 | -0.08 | -2.67 | 0.13 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.14

- Top 1% of name-days: -618% of the gross P&L (19% of the absolute contributions); top 10 names: -89%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.62% against 0.34%).
- Against the market: long side 0.28% a year (Sharpe 0.16), short side 0.06% (Sharpe 0.02; positive = its names lagged the market); long share 82%. Raw: long 8.34%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 148% | 0.51% | 0.35 | 0.35 |
| mid | 6% | 0.02% | 0.01 | 0.34 |
| high | -54% | -0.18% | -0.17 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.082% | -24.0% | 2309 |
| ONCE@2015-01-30 |  | -0.075% | -21.8% | 968 |
| FLGT@2016-09-29 | FLGT | -0.074% | -21.6% | 435 |
| FPRX@2013-09-18 | FPRX | -0.070% | -20.5% | 1148 |
| GME@2004-01-02 | GME | -0.062% | -18.2% | 2276 |
| CRC@2014-12-01 | CRC | 0.059% | 17.3% | 936 |
| XON@2013-08-08 |  | 0.058% | 17.1% | 1336 |
| PRTA@2012-12-21 | PRTA | -0.057% | -16.8% | 1902 |
| GTHX@2017-05-17 | GTHX | -0.054% | -15.8% | 852 |
| AKN@2004-11-24 | AKRX | 0.053% | 15.6% | 1754 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00534 | 120.1% | -0.6418% | -18.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00179 | 295.4% | -0.5282% | -15.5% |  |
| 2015-10-15 | FPRX@2013-09-18 | FPRX | -0.00573 | 65.2% | -0.3734% | -10.9% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00498 | 71.5% | -0.3556% | -10.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00203 | 170.8% | -0.3460% | -10.1% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00468 | 72.7% | -0.3404% | -10.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00247 | 114.4% | -0.2822% | -8.3% |  |
| 2020-02-20 | BXC@2004-12-14 | BXC | -0.00683 | 40.7% | -0.2777% | -8.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00312 | 87.0% | -0.2716% | -8.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00285 | 95.1% | -0.2711% | -7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.08 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **40,770**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
