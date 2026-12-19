# r2_sh79_flow_in_constrained_names__inv

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; the weight inverted: -M_10(a) * (1 - xr(CI)), 1.5 in the least to 0.5 in the most constrained stock.

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.81 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 11% / -0% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.78 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.64 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -1.14 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 6.4% |
| cost-model cost a year | 2.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / -0.22% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.53 |
| residual Sharpe after momentum and reversal | 0.50 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.66 |
| rank IC x 100 | -0.04 | -0.04 |
| IC t-stat | -0.78 | -0.61 |
| P&L t-stat, gross, unsmoothed | 1.91 | 1.61 |
| Sharpe, gross, best-net half-life | 0.51 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.64 | **0.50** | 0.01 | 0.04 | 0.03 |
| unsmoothed (h0) | 0.64 | 0.50 | 0.01 | 0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.21 | -0.04 | 0.01 | 0.00 | 0.01 | 0.01 | -0.14 | -0.08 | 0.17 | -0.02 | -0.03 | -0.02 | -0.02 | 0.01 | 0.11 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.64 | 0.64 | -2.60% | 2.98% | 23.7% |
| 2 | -1.63 | 0.49 | -1.62% | 1.86% | 14.8% |
| 5 | -1.14 | 0.52 | -1.17% | 1.45% | 11.5% |
| 10 | -0.83 | 0.51 | -0.89% | 1.19% | 9.4% |
| 20 | -0.59 | 0.50 | -0.67% | 0.99% | 7.9% |
| 40 | -0.41 | 0.47 | -0.52% | 0.86% | 6.8% |
| 60 | -0.26 | 0.51 | -0.36% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.05 | -0.06 | -0.05 | -0.04 | -0.01 | 0.01 | 0.01 | 0.01 | 0.03 | 0.03 | 0.02 | 0.03 | 0.03 | 0.03 | 0.04 | 0.04 | 0.05 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | 0.75 | -3.47 | 0.75 | -3.47 | 1.00 | 0.03 |
| 2013 | 0.30 | 1.50 | -3.35 | 1.50 | -3.35 | 0.83 | -0.31 |
| 2014 | 0.53 | 3.04 | -0.64 | 3.04 | -0.64 | 0.50 | -0.09 |
| 2015 | 0.15 | 1.39 | -2.31 | 1.39 | -2.31 | -0.96 | -1.88 |
| 2016 | -0.26 | 0.14 | -3.32 | 0.14 | -3.32 | 0.56 | -0.37 |
| 2017 | 0.10 | 2.06 | -1.93 | 2.06 | -1.93 | 0.60 | -0.34 |
| 2018 | -0.35 | -0.13 | -3.54 | -0.13 | -3.54 | 1.06 | 0.18 |
| 2019 | -0.32 | -1.69 | -4.88 | -1.69 | -4.88 | 0.38 | -0.46 |
| 2020 | -0.11 | 0.41 | -1.68 | 0.41 | -1.68 | -0.21 | -0.76 |
| 2021 | -0.19 | 0.02 | -2.64 | 0.02 | -2.64 | 1.73 | 1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.64

- Top 1% of name-days: 56% of the gross P&L (11% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 0.77% against 0.63%).
- Against the market: long side 0.82% a year (Sharpe 1.12), short side -0.19% (Sharpe -0.27; positive = its names lagged the market); long share 131%. Raw: long 8.70%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.13% | 0.19 | 0.33 |
| mid | 42% | 0.26% | 0.41 | 0.32 |
| high | 38% | 0.24% | 0.44 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HP@2004-01-02 | HP | 0.033% | 5.2% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.031% | -4.9% | 1574 |
| ENSG@2007-11-09 | ENSG | 0.027% | 4.2% | 2508 |
| MGNX@2013-10-10 | MGNX | -0.026% | -4.2% | 1742 |
| CTMX@2015-10-08 | CTMX | -0.026% | -4.1% | 946 |
| LXU@2004-01-02 | LXU | -0.026% | -4.1% | 1592 |
| GME@2004-01-02 | GME | 0.025% | 3.9% | 2252 |
| IIVI@2004-01-02 | IIVI | 0.024% | 3.8% | 2517 |
| TCBI@2004-01-02 | TCBI | -0.023% | -3.6% | 2517 |
| AERI@2013-10-25 | AERI | 0.022% | 3.6% | 1723 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00110 | 230.9% | -0.2538% | -4.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00085 | 281.1% | -0.2381% | -3.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00121 | 146.0% | -0.1773% | -2.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00072 | 193.5% | -0.1402% | -2.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00106 | 119.6% | -0.1272% | -2.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00105 | 112.2% | -0.1178% | -1.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00107 | 101.1% | 0.1079% | 1.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00112 | 84.2% | -0.0943% | -1.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00100 | 92.6% | -0.0930% | -1.5% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00109 | 81.6% | -0.0889% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.02 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **82,154**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
