# r2_sh79_flow_in_constrained_names__w5

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; w = 5 (catalogue window).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 12% / -10% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.45 |
| IC t-stat (Newey-West, 10 lags) | -1.29 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -1.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.85 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.55 |
| annual return, net of 5 bps | -0.84% |
| daily turnover | 7.8% |
| cost-model cost a year | 2.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / -0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.41 |
| residual Sharpe after momentum and reversal | 0.37 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.56 |
| rank IC x 100 | -0.07 | -0.06 |
| IC t-stat | -1.29 | -0.98 |
| P&L t-stat, gross, unsmoothed | 1.37 | 1.26 |
| Sharpe, gross, best-net half-life | 0.23 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.37** | 0.01 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.45 | 0.37 | 0.01 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.20 | -0.07 | 0.03 | 0.01 | -0.03 | -0.01 | -0.13 | -0.08 | 0.17 | -0.00 | -0.02 | -0.01 | -0.00 | 0.01 | 0.10 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.85 | 0.45 | -4.39% | 4.65% | 36.9% |
| 2 | -2.34 | 0.21 | -2.75% | 2.75% | 21.8% |
| 5 | -1.63 | 0.19 | -1.99% | 1.96% | 15.6% |
| 10 | -1.19 | 0.19 | -1.52% | 1.52% | 12.1% |
| 20 | -0.88 | 0.19 | -1.22% | 1.23% | 9.8% |
| 40 | -0.65 | 0.20 | -0.99% | 1.05% | 8.3% |
| 60 | -0.49 | 0.23 | -0.84% | 0.98% | 7.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.10 | -0.12 | -0.12 | -0.11 | -0.09 | -0.08 | -0.08 | -0.04 | -0.02 | -0.01 | 0.01 | 0.02 | -0.01 | 0.00 | -0.00 | -0.02 | -0.02 | -0.00 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | 0.71 | -4.70 | 0.71 | -4.70 | 0.45 | -0.35 |
| 2013 | 0.17 | 1.01 | -5.20 | 1.01 | -5.20 | 0.61 | -0.43 |
| 2014 | 0.41 | 2.04 | -2.59 | 2.04 | -2.59 | 0.56 | -0.07 |
| 2015 | 0.21 | 1.04 | -3.69 | 1.04 | -3.69 | -1.29 | -2.18 |
| 2016 | -0.11 | 1.32 | -3.04 | 1.32 | -3.04 | 0.76 | -0.17 |
| 2017 | 0.25 | 1.98 | -3.13 | 1.98 | -3.13 | 0.36 | -0.52 |
| 2018 | -0.40 | -0.14 | -4.38 | -0.14 | -4.38 | 1.00 | 0.15 |
| 2019 | -0.36 | -1.40 | -5.72 | -1.40 | -5.72 | -0.37 | -1.16 |
| 2020 | -0.26 | -0.28 | -3.17 | -0.28 | -3.17 | -0.44 | -0.94 |
| 2021 | -0.38 | -0.68 | -4.27 | -0.68 | -4.27 | 0.89 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: 30% of the gross P&L (12% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 0.68% against 0.51%).
- Against the market: long side 0.81% a year (Sharpe 1.10), short side -0.29% (Sharpe -0.36; positive = its names lagged the market); long share 157%. Raw: long 8.69%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -38% | -0.20% | -0.26 | 0.33 |
| mid | 58% | 0.30% | 0.40 | 0.35 |
| high | 80% | 0.41% | 0.67 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.043% | 8.5% | 2252 |
| HP@2004-01-02 | HP | 0.037% | 7.2% | 2517 |
| AGIO@2013-07-24 | AGIO | 0.037% | 7.1% | 1868 |
| ZGNX@2010-11-23 | ZGNX | -0.035% | -6.9% | 1574 |
| IPOA@2017-09-29 | SPCE | -0.034% | -6.7% | 545 |
| MGNX@2013-10-10 | MGNX | -0.033% | -6.4% | 1742 |
| SNTA@2007-02-06 | MDGL | -0.033% | -6.3% | 1319 |
| TLRY@2018-07-19 | TLRY | -0.032% | -6.2% | 588 |
| LXU@2004-01-02 | LXU | -0.032% | -6.1% | 1592 |
| GEB@2004-01-02 | INO | 0.031% | 6.1% | 1305 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00105 | 281.1% | -0.2940% | -5.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00103 | 230.9% | -0.2372% | -4.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00108 | 193.5% | -0.2092% | -4.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00132 | 151.2% | -0.1993% | -3.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00085 | 199.7% | -0.1704% | -3.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00114 | 146.0% | -0.1660% | -3.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00120 | 134.8% | 0.1621% | 3.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00111 | 145.0% | -0.1602% | -3.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00111 | 130.4% | -0.1452% | -2.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00104 | 130.0% | -0.1346% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | 0.08 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **81,293**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
