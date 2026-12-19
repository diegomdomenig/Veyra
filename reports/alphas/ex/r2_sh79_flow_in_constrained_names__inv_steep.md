# r2_sh79_flow_in_constrained_names__inv_steep

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; the weight inverted and steeper: -M_10(a) * 2 * (0.5 - xr(CI)), 2 in the least to 0 in the most constrained stock.

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 10% / 0% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.30 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.71 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 6.5% |
| cost-model cost a year | 1.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / -0.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.78 | 0.61 |
| residual Sharpe after momentum and reversal | 0.61 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.73 |
| rank IC x 100 | -0.02 | -0.01 |
| IC t-stat | -0.30 | -0.13 |
| P&L t-stat, gross, unsmoothed | 2.36 | 1.87 |
| Sharpe, gross, best-net half-life | 0.70 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.78 | **0.61** | 0.02 | 0.05 | 0.05 |
| unsmoothed (h0) | 0.78 | 0.61 | 0.02 | 0.05 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.19 | -0.06 | -0.00 | 0.02 | -0.03 | 0.01 | -0.16 | -0.06 | 0.15 | -0.03 | -0.03 | -0.01 | -0.03 | -0.01 | 0.11 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.71 | 0.78 | -2.44% | 2.90% | 23.0% |
| 2 | -1.61 | 0.67 | -1.48% | 1.84% | 14.6% |
| 5 | -1.09 | 0.72 | -1.03% | 1.46% | 11.6% |
| 10 | -0.76 | 0.73 | -0.74% | 1.21% | 9.6% |
| 20 | -0.49 | 0.73 | -0.51% | 1.02% | 8.1% |
| 40 | -0.30 | 0.69 | -0.35% | 0.88% | 7.0% |
| 60 | -0.16 | 0.70 | -0.20% | 0.81% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.02 | -0.04 | -0.03 | -0.02 | 0.02 | 0.04 | 0.04 | 0.04 | 0.05 | 0.05 | 0.04 | 0.05 | 0.04 | 0.04 | 0.05 | 0.04 | 0.05 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | 0.49 | -4.00 | 0.49 | -4.00 | 1.06 | -0.00 |
| 2013 | 0.29 | 1.48 | -3.55 | 1.48 | -3.55 | 0.94 | -0.40 |
| 2014 | 0.50 | 3.29 | -0.70 | 3.29 | -0.70 | 0.59 | -0.03 |
| 2015 | 0.16 | 1.87 | -2.07 | 1.87 | -2.07 | 0.34 | -0.76 |
| 2016 | -0.21 | 0.39 | -3.28 | 0.39 | -3.28 | 0.55 | -0.45 |
| 2017 | 0.09 | 2.42 | -1.86 | 2.42 | -1.86 | 0.72 | -0.30 |
| 2018 | -0.27 | -0.25 | -3.86 | -0.25 | -3.86 | 0.84 | -0.14 |
| 2019 | -0.27 | -1.36 | -4.78 | -1.36 | -4.78 | 1.04 | 0.12 |
| 2020 | -0.09 | 0.28 | -1.90 | 0.28 | -1.90 | -0.26 | -0.84 |
| 2021 | -0.12 | 0.43 | -2.49 | 0.43 | -2.49 | 2.21 | 1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.78

- Top 1% of name-days: 35% of the gross P&L (10% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 0.82% against 0.71%).
- Against the market: long side 0.90% a year (Sharpe 0.92), short side -0.20% (Sharpe -0.21; positive = its names lagged the market); long share 128%. Raw: long 8.78%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.23% | 0.35 | 0.34 |
| mid | 30% | 0.21% | 0.37 | 0.31 |
| high | 38% | 0.27% | 0.52 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HP@2004-01-02 | HP | 0.031% | 4.3% | 2517 |
| ENSG@2007-11-09 | ENSG | 0.029% | 4.0% | 2508 |
| LXU@2004-01-02 | LXU | -0.026% | -3.7% | 1592 |
| MGNX@2013-10-10 | MGNX | -0.026% | -3.7% | 1742 |
| ZGNX@2010-11-23 | ZGNX | -0.025% | -3.5% | 1574 |
| CTMX@2015-10-08 | CTMX | -0.024% | -3.4% | 946 |
| VRTU@2007-08-03 |  | 0.023% | 3.3% | 1354 |
| EQT@2004-01-02 | EQT | 0.022% | 3.1% | 2517 |
| MNTA@2004-06-22 |  | -0.021% | -3.0% | 2206 |
| BABY@2004-01-02 | NTUS | 0.021% | 3.0% | 2475 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00107 | 230.9% | -0.2473% | -3.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00080 | 281.1% | -0.2259% | -3.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00113 | 146.0% | -0.1650% | -2.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00101 | 119.6% | -0.1209% | -1.7% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00103 | 101.1% | 0.1043% | 1.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00092 | 112.2% | -0.1035% | -1.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00106 | 92.6% | -0.0983% | -1.4% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00113 | 84.2% | -0.0953% | -1.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00099 | -89.9% | -0.0889% | -1.3% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00066 | 130.4% | -0.0864% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.04 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **82,168**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
