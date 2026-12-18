# r2_ps55_rev_gate_illiq_shock__1530_iprev_bot

__1530_gate_iprev within the less liquid half.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.31** |
| Sharpe, gross, unsmoothed | 2.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.26 / 2.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.42 / 2.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 2.97 |
| IC t-stat (Newey-West, 10 lags) | 9.33 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0064 / 9.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 7.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.32 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -2.65 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 12.0% |
| cost-model cost a year | 6.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 0.43% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.31 | 2.26 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.31 | 2.26 |
| residual Sharpe after momentum and reversal | 2.26 | 2.24 |
| Sharpe, gross, returns clipped at ±30% | 2.42 | 2.35 |
| rank IC x 100 | 0.42 | 0.42 |
| IC t-stat | 9.33 | 9.27 |
| P&L t-stat, gross, unsmoothed | 7.50 | 7.50 |
| Sharpe, gross, best-net half-life | 0.61 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.31 | **2.26** | -0.01 | 0.03 | 0.01 |
| unsmoothed (h0) | 2.31 | 2.26 | -0.01 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.02 | 0.08 | -0.02 | -0.00 | -0.00 | 0.15 | 0.02 | 0.05 | 0.07 | -0.02 | -0.03 | -0.01 | -0.01 | 0.04 | 0.04 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.32 | 2.31 | -8.09% | 11.35% | 90.1% |
| 2 | -2.43 | 1.81 | -3.97% | 6.69% | 53.1% |
| 5 | -1.55 | 1.32 | -2.60% | 4.57% | 36.3% |
| 10 | -1.13 | 0.98 | -1.92% | 3.33% | 26.4% |
| 20 | -0.80 | 0.73 | -1.39% | 2.41% | 19.1% |
| 40 | -0.47 | 0.63 | -0.86% | 1.77% | 14.1% |
| 60 | -0.30 | 0.61 | -0.58% | 1.51% | 12.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.19 | 0.13 | 0.03 | 0.03 | 0.00 | 0.05 | -0.01 | -0.05 | -0.08 | 0.03 | 0.01 | -0.05 | -0.13 | -0.01 | 0.03 | 0.03 | -0.01 | 0.05 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 3.67 | -5.66 | 3.67 | -5.66 | 1.58 | 0.49 |
| 2013 | 0.54 | 3.14 | -7.21 | 3.14 | -7.21 | 1.01 | -0.18 |
| 2014 | 0.28 | 2.33 | -6.58 | 2.33 | -6.58 | 1.40 | 0.79 |
| 2015 | 0.54 | 2.76 | -5.27 | 2.76 | -5.27 | -1.02 | -2.02 |
| 2016 | 0.47 | 2.32 | -5.14 | 2.32 | -5.14 | 1.95 | 0.82 |
| 2017 | 0.28 | 3.12 | -5.34 | 3.12 | -5.34 | 0.07 | -1.01 |
| 2018 | 0.07 | 1.24 | -7.18 | 1.24 | -7.18 | 1.74 | 0.70 |
| 2019 | 0.59 | 2.35 | -5.18 | 2.35 | -5.18 | 0.02 | -0.85 |
| 2020 | 0.66 | 2.33 | -2.65 | 2.33 | -2.65 | -0.21 | -0.98 |
| 2021 | 0.21 | 0.82 | -6.61 | 0.82 | -6.61 | -0.04 | -0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.31

- Top 1% of name-days: 23% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 2.42 (return a year 3.45% against 3.50%).
- Against the market: long side 1.91% a year (Sharpe 1.00), short side 1.59% (Sharpe 0.86; positive = its names lagged the market); long share 55%. Raw: long 9.80%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 2.62% | 2.00 | 0.66 |
| mid | 25% | 0.89% | 0.96 | 0.34 |
| high | -0% | -0.00% | -0.33 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.086% | 2.5% | 297 |
| UNT@2004-01-02 | UNT | -0.067% | -1.9% | 1929 |
| SNTA@2007-02-06 | MDGL | 0.057% | 1.6% | 1113 |
| ITCI@2014-01-31 | ITCI | -0.052% | -1.5% | 1395 |
| TMSTw@2014-06-19 | TMST | -0.051% | -1.5% | 1173 |
| EHTH@2006-10-13 | EHTH | 0.046% | 1.3% | 1270 |
| SGMS@2004-01-02 | SGMS | 0.045% | 1.3% | 1782 |
| OMI@2004-01-02 | OMI | 0.045% | 1.3% | 2144 |
| ZONA@2004-01-02 | RPRX | 0.045% | 1.3% | 673 |
| UCO@2004-01-02 | AROC | 0.044% | 1.3% | 1741 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00194 | 281.1% | 0.5458% | 1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00197 | 193.5% | -0.3820% | -1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00184 | 145.0% | 0.2661% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00177 | 130.4% | -0.2302% | -0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00186 | 119.6% | 0.2227% | 0.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00237 | 92.6% | -0.2194% | -0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00137 | 146.0% | 0.1996% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00209 | 95.1% | -0.1986% | -0.6% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00282 | 66.0% | 0.1858% | 0.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00245 | -75.9% | -0.1856% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.71 | 0.31 | -3.02 |

## Trials

Trials in this window, every evaluation counted: **60,426**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
