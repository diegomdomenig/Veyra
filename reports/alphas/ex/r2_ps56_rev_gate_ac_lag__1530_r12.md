# r2_ps56_rev_gate_ac_lag__1530_r12

z at 15:30 times clip(mean(rho_1, rho_2))/0.3 (the lag earned and the next).

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.45** |
| Sharpe, gross, unsmoothed | 1.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.49 / 1.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.49 / 1.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 12% / 10% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 2.42 |
| IC t-stat (Newey-West, 10 lags) | 6.99 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 6.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.94 |
| Sharpe, net of 5 bps/side, best-gross half-life | -11.02 |
| Sharpe, net, traded one session later | -1.22 |
| Sharpe, net of the cost model ($100M) | -3.75 |
| annual return, net of 5 bps | -1.45% |
| daily turnover | 18.2% |
| cost-model cost a year | 6.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 0.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.45 | 1.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.45 | 1.25 |
| residual Sharpe after momentum and reversal | 1.49 | 1.30 |
| Sharpe, gross, returns clipped at ±30% | 1.49 | 1.31 |
| rank IC x 100 | 0.39 | 0.42 |
| IC t-stat | 6.99 | 6.83 |
| P&L t-stat, gross, unsmoothed | 4.43 | 4.16 |
| Sharpe, gross, best-net half-life | 0.71 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.94 | -0.85 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.45 | **1.49** | -0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | 1.45 | 1.49 | -0.00 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.02 | -0.03 | 0.03 | -0.01 | 0.03 | -0.13 | -0.06 | 0.05 | -0.09 | 0.01 | 0.04 | 0.01 | -0.01 | 0.06 | 0.06 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.02 | 1.45 | -14.19% | 15.80% | 125.4% |
| 2 | -6.35 | 0.95 | -9.13% | 10.25% | 81.3% |
| 5 | -4.56 | 0.65 | -6.39% | 7.04% | 55.9% |
| 10 | -3.22 | 0.66 | -4.46% | 5.12% | 40.7% |
| 20 | -2.04 | 0.77 | -2.86% | 3.70% | 29.3% |
| 40 | -1.25 | 0.76 | -1.83% | 2.71% | 21.5% |
| 60 | -0.94 | 0.71 | -1.45% | 2.30% | 18.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | -0.02 | 0.00 | 0.02 | -0.08 | -0.12 | -0.00 | -0.01 | 0.03 | -0.04 | 0.00 | -0.01 | 0.02 | 0.00 | 0.04 | -0.00 | 0.04 | 0.01 | 0.02 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 1.57 | -16.48 | 1.57 | -16.48 | 4.37 | 2.24 |
| 2013 | 0.48 | 1.85 | -17.81 | 1.85 | -17.81 | 1.25 | -1.21 |
| 2014 | 0.43 | 2.49 | -16.07 | 2.49 | -16.07 | 1.46 | -0.26 |
| 2015 | 0.35 | 1.96 | -14.14 | 1.96 | -14.14 | -0.30 | -2.13 |
| 2016 | 0.37 | 1.33 | -11.68 | 1.33 | -11.68 | 0.63 | -1.24 |
| 2017 | 0.21 | -0.64 | -19.73 | -0.64 | -19.73 | 0.07 | -1.96 |
| 2018 | 0.29 | 2.10 | -14.83 | 2.10 | -14.83 | 1.54 | -0.29 |
| 2019 | 0.64 | 2.88 | -13.62 | 2.88 | -13.62 | -0.19 | -1.58 |
| 2020 | 0.41 | 1.41 | -4.46 | 1.41 | -4.46 | 0.54 | -0.68 |
| 2021 | 0.35 | 1.40 | -10.54 | 1.40 | -10.54 | -0.58 | -1.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.45

- Top 1% of name-days: 15% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.49 (return a year 1.78% against 1.87%).
- Against the market: long side 0.63% a year (Sharpe 0.88), short side 1.23% (Sharpe 1.64; positive = its names lagged the market); long share 34%. Raw: long 8.52%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 1.30% | 1.70 | 0.33 |
| mid | 15% | 0.28% | 0.38 | 0.33 |
| high | 15% | 0.29% | 0.48 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NLNK@2011-11-11 | NLNK | 0.036% | 1.9% | 1049 |
| PETD@2004-01-02 | PDCE | 0.034% | 1.8% | 2517 |
| AVII@2004-01-02 | SRPT | 0.033% | 1.7% | 2327 |
| ICPT@2012-10-11 | ICPT | 0.032% | 1.7% | 2013 |
| SM@2004-01-02 | SM | -0.028% | -1.5% | 2307 |
| OVAS@2013-04-30 | OVAS | 0.027% | 1.4% | 463 |
| ZAGG@2009-11-10 | ZAGG | 0.026% | 1.4% | 1087 |
| NNBR@2004-02-06 | NNBR | 0.026% | 1.4% | 1153 |
| EGRX@2014-02-12 | EGRX | -0.025% | -1.3% | 1680 |
| HLF@2004-12-16 | HLF | 0.025% | 1.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00100 | 171.6% | -0.1724% | -0.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00057 | 281.1% | 0.1608% | 0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00107 | 134.8% | 0.1437% | 0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00072 | 199.7% | 0.1430% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00097 | 121.7% | 0.1181% | 0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00079 | 146.0% | -0.1147% | -0.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00160 | 67.9% | -0.1089% | -0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00100 | 108.0% | 0.1082% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00083 | 130.4% | 0.1081% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00075 | 130.0% | -0.0974% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.33 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **66,621**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
