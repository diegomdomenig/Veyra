# r2_sh79_flow_in_constrained_names__inv_steep_xflow

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; the inverted steep weight on CI without its flow component: -M_10(a) * 2 * (0.5 - xr(CI)), all names.

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 10% / 1% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.33 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.66 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 6.4% |
| cost-model cost a year | 1.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / -0.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.62 |
| residual Sharpe after momentum and reversal | 0.62 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.74 |
| rank IC x 100 | -0.02 | -0.01 |
| IC t-stat | -0.33 | -0.26 |
| P&L t-stat, gross, unsmoothed | 2.41 | 1.92 |
| Sharpe, gross, best-net half-life | 0.62 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.80 | **0.62** | 0.02 | 0.05 | 0.05 |
| unsmoothed (h0) | 0.80 | 0.62 | 0.02 | 0.05 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.19 | -0.03 | 0.01 | -0.01 | 0.04 | 0.01 | -0.17 | -0.05 | 0.15 | -0.04 | -0.04 | -0.03 | -0.02 | 0.02 | 0.12 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.66 | 0.80 | -2.39% | 2.86% | 22.7% |
| 2 | -1.58 | 0.69 | -1.44% | 1.82% | 14.5% |
| 5 | -1.06 | 0.74 | -1.00% | 1.45% | 11.5% |
| 10 | -0.74 | 0.73 | -0.73% | 1.20% | 9.5% |
| 20 | -0.49 | 0.71 | -0.52% | 1.01% | 8.0% |
| 40 | -0.35 | 0.63 | -0.40% | 0.87% | 6.9% |
| 60 | -0.24 | 0.62 | -0.30% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.02 | -0.04 | -0.03 | -0.02 | 0.02 | 0.05 | 0.04 | 0.04 | 0.05 | 0.05 | 0.04 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | 0.26 | -4.13 | 0.26 | -4.13 | 0.81 | -0.28 |
| 2013 | 0.31 | 1.65 | -3.37 | 1.65 | -3.37 | 1.08 | -0.25 |
| 2014 | 0.50 | 3.24 | -0.74 | 3.24 | -0.74 | 0.48 | -0.13 |
| 2015 | 0.15 | 1.92 | -2.05 | 1.92 | -2.05 | -0.19 | -1.27 |
| 2016 | -0.23 | 0.35 | -3.32 | 0.35 | -3.32 | 0.24 | -0.76 |
| 2017 | 0.12 | 2.42 | -1.80 | 2.42 | -1.80 | 0.69 | -0.33 |
| 2018 | -0.28 | -0.20 | -3.80 | -0.20 | -3.80 | 1.03 | 0.06 |
| 2019 | -0.27 | -1.36 | -4.77 | -1.36 | -4.77 | 0.81 | -0.12 |
| 2020 | -0.08 | 0.38 | -1.75 | 0.38 | -1.75 | -0.05 | -0.61 |
| 2021 | -0.12 | 0.52 | -2.39 | 0.52 | -2.39 | 2.15 | 1.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.80

- Top 1% of name-days: 42% of the gross P&L (10% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 0.83% against 0.72%).
- Against the market: long side 0.93% a year (Sharpe 0.93), short side -0.22% (Sharpe -0.22; positive = its names lagged the market); long share 130%. Raw: long 8.81%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.17% | 0.26 | 0.34 |
| mid | 36% | 0.26% | 0.45 | 0.31 |
| high | 40% | 0.29% | 0.55 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HP@2004-01-02 | HP | 0.031% | 4.3% | 2517 |
| ENSG@2007-11-09 | ENSG | 0.028% | 3.9% | 2508 |
| MGNX@2013-10-10 | MGNX | -0.025% | -3.5% | 1742 |
| LXU@2004-01-02 | LXU | -0.024% | -3.4% | 1592 |
| CTMX@2015-10-08 | CTMX | -0.024% | -3.4% | 946 |
| VRTU@2007-08-03 |  | 0.023% | 3.2% | 1354 |
| ZGNX@2010-11-23 | ZGNX | -0.023% | -3.2% | 1574 |
| TCBI@2004-01-02 | TCBI | -0.022% | -3.0% | 2517 |
| EQT@2004-01-02 | EQT | 0.021% | 3.0% | 2517 |
| BABY@2004-01-02 | NTUS | 0.021% | 3.0% | 2475 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00106 | 230.9% | -0.2452% | -3.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00081 | 281.1% | -0.2282% | -3.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00114 | 146.0% | -0.1665% | -2.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00103 | 119.6% | -0.1227% | -1.7% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00102 | 101.1% | 0.1036% | 1.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00089 | 112.2% | -0.1000% | -1.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00106 | 92.6% | -0.0983% | -1.4% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00112 | 84.2% | -0.0944% | -1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00069 | 130.4% | -0.0896% | -1.2% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00097 | -89.9% | -0.0875% | -1.2% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.04 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **82,616**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
