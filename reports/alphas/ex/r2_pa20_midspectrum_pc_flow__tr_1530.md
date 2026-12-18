# r2_pa20_midspectrum_pc_flow__tr_1530

__tr with the partial day t to 15:30 as the newer of the 2 days (residual of close t-1 to 15:30 on the same loadings).

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.27 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 86% / 12% / 21% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.11 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.69 |
| Sharpe, net, traded one session later | -1.21 |
| Sharpe, net of the cost model ($100M) | -3.33 |
| annual return, net of 5 bps | -2.26% |
| daily turnover | 14.8% |
| cost-model cost a year | 6.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.12% / -0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.28 | 0.28 |
| residual Sharpe after momentum and reversal | 0.48 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.27 |
| rank IC x 100 | 0.01 | 0.02 |
| IC t-stat | 0.11 | 0.24 |
| P&L t-stat, gross, unsmoothed | 1.11 | 1.15 |
| Sharpe, gross, best-net half-life | -0.08 | -0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.17 | -1.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.28 | **0.48** | -0.06 | -0.09 | 0.05 |
| unsmoothed (h0) | 0.28 | 0.48 | -0.06 | -0.09 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.07 | -0.05 | 0.02 | -0.06 | -0.09 | 0.17 | 0.22 | 0.00 | 0.05 | -0.06 | -0.08 | 0.02 | -0.01 | 0.03 | 0.10 | -1.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.69 | 0.28 | -11.93% | 12.27% | 97.4% |
| 2 | -3.80 | 0.02 | -8.01% | 7.80% | 61.9% |
| 5 | -2.83 | -0.10 | -5.86% | 5.41% | 42.9% |
| 10 | -2.30 | -0.13 | -4.44% | 3.94% | 31.3% |
| 20 | -1.83 | -0.12 | -3.35% | 2.89% | 22.9% |
| 40 | -1.39 | -0.11 | -2.62% | 2.16% | 17.1% |
| 60 | -1.17 | -0.08 | -2.26% | 1.86% | 14.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.07 | -0.20 | -0.17 | 0.10 | 0.04 | -0.01 | 0.07 | 0.13 | -0.03 | -0.18 | -0.14 | 0.01 | 0.09 | 0.13 | 0.07 | -0.02 | -0.03 | 0.08 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | -0.74 | -10.80 | -0.74 | -10.80 | -1.05 | -2.64 |
| 2013 | 0.07 | 0.65 | -9.64 | 0.65 | -9.64 | 1.97 | 0.30 |
| 2014 | -0.06 | -0.17 | -9.31 | -0.17 | -9.31 | -0.19 | -1.50 |
| 2015 | 0.20 | 0.80 | -7.48 | 0.80 | -7.48 | 0.36 | -1.09 |
| 2016 | -0.03 | -0.71 | -8.72 | -0.71 | -8.72 | -1.58 | -2.98 |
| 2017 | -0.21 | -1.20 | -9.93 | -1.20 | -9.93 | -0.78 | -2.10 |
| 2018 | 0.03 | 0.92 | -8.81 | 0.92 | -8.81 | 0.25 | -1.03 |
| 2019 | 0.21 | 1.09 | -6.90 | 1.09 | -6.90 | 0.29 | -0.91 |
| 2020 | 0.22 | 1.01 | -1.66 | 1.01 | -1.66 | -0.69 | -1.37 |
| 2021 | -0.33 | 0.11 | -5.09 | 0.11 | -5.09 | 0.87 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.28

- Top 1% of name-days: 86% of the gross P&L (12% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.54% against 0.59%).
- Against the market: long side 0.26% a year (Sharpe 0.21), short side 0.32% (Sharpe 0.24; positive = its names lagged the market); long share 45%. Raw: long 8.15%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.13% | 0.12 | 0.34 |
| mid | 53% | 0.31% | 0.29 | 0.34 |
| high | 25% | 0.15% | 0.15 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.038% | 6.3% | 1449 |
| SGMS@2004-01-02 | SGMS | -0.036% | -6.1% | 2517 |
| CSIQ@2006-11-09 | CSIQ | 0.035% | 5.9% | 2088 |
| TDSC@2004-01-02 | DDD | 0.032% | 5.4% | 2375 |
| AIMT@2015-08-06 | AIMT | 0.032% | 5.4% | 853 |
| CSTM@2013-05-23 | CSTM | -0.032% | -5.4% | 1537 |
| CRC@2014-12-01 | CRC | -0.029% | -4.9% | 886 |
| CD@2004-01-02 | CAR | 0.028% | 4.8% | 2517 |
| CHEF@2011-07-28 | CHEF | 0.028% | 4.7% | 743 |
| SPWRA@2008-09-30 | SPWR | 0.028% | 4.7% | 2221 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00133 | 151.2% | -0.2018% | -3.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00079 | 230.9% | 0.1833% | 3.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00100 | 171.6% | 0.1709% | 2.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00087 | 168.1% | 0.1460% | 2.5% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00120 | 101.1% | -0.1211% | -2.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00116 | 103.9% | 0.1202% | 2.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00105 | 114.4% | -0.1199% | -2.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00122 | 98.0% | 0.1197% | 2.0% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00132 | 88.3% | -0.1167% | -2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00078 | 146.0% | -0.1146% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.01 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **37,634**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
