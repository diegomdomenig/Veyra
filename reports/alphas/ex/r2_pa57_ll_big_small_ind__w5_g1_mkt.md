# r2_pa57_ll_big_small_ind__w5_g1_mkt

Hou's weekly lead: the leaders' residuals summed over the last 5 sessions to t-1 / the follower's sd (gamma = 1), market + style.

Family PX-A, catalogue idea PA57; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.32** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.23 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.32 / -0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -42% / 14% / -2% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.61 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 8.3% |
| cost-model cost a year | 3.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.41% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 60% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.83.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.08 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.14 | -0.12 |
| residual Sharpe after momentum and reversal | 0.23 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.12 |
| rank IC x 100 | -0.10 | -0.03 |
| IC t-stat | -0.61 | -0.15 |
| P&L t-stat, gross, unsmoothed | -0.42 | -0.36 |
| Sharpe, gross, best-net half-life | 0.32 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.32 | **0.23** | 0.41 | -0.18 | 0.45 |
| unsmoothed (h0) | -0.14 | 0.40 | 0.01 | -0.47 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.23 | 0.08 | 0.05 | -0.03 | -0.03 | 0.49 | 0.17 | 0.24 | 0.17 | -0.31 | -0.34 | -0.24 | -0.22 | 0.21 | 0.37 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.42 | -0.14 | -8.10% | 7.40% | 58.7% |
| 2 | -1.34 | -0.05 | -4.75% | 4.31% | 34.2% |
| 5 | -0.86 | 0.06 | -3.15% | 3.11% | 24.7% |
| 10 | -0.65 | 0.05 | -2.39% | 2.34% | 18.6% |
| 20 | -0.39 | 0.14 | -1.44% | 1.73% | 13.7% |
| 40 | -0.12 | 0.29 | -0.45% | 1.26% | 10.0% |
| 60 | -0.03 | 0.32 | -0.12% | 1.05% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.27 | -0.06 | 0.01 | 0.00 | 0.07 | 0.07 | 0.01 | -0.11 | -0.12 | -0.15 | -0.02 | 0.16 | 0.16 | -0.03 | -0.02 | -0.14 | -0.42 | -0.38 | -0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 0.28 | -0.30 | 0.23 | -3.37 | 0.28 | -0.30 |
| 2013 | -0.62 | 1.13 | 0.45 | -1.07 | -5.61 | 1.13 | 0.45 |
| 2014 | 0.07 | 0.12 | -0.31 | 1.12 | -2.06 | 0.12 | -0.31 |
| 2015 | -0.09 | 0.22 | -0.11 | -0.37 | -2.74 | 0.22 | -0.11 |
| 2016 | 0.06 | -0.49 | -0.90 | -0.10 | -2.48 | -0.49 | -0.90 |
| 2017 | -0.03 | 0.41 | 0.04 | 0.18 | -2.02 | 0.41 | 0.04 |
| 2018 | -0.05 | 1.66 | 1.26 | 0.28 | -2.30 | 1.66 | 1.26 |
| 2019 | -0.52 | -0.45 | -0.90 | -0.53 | -3.12 | -0.45 | -0.90 |
| 2020 | -0.90 | 0.78 | 0.62 | -1.52 | -2.87 | 0.78 | 0.62 |
| 2021 | 0.70 | -0.47 | -0.94 | 1.31 | -0.74 | -0.47 | -0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.32

- Top 1% of name-days: -42% of the gross P&L (14% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 1.18% against 1.18%).
- Against the market: long side 0.78% a year (Sharpe 0.43), short side 0.41% (Sharpe 0.16; positive = its names lagged the market); long share 66%. Raw: long 8.64%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.21% | 0.12 | 0.41 |
| mid | 54% | 0.64% | 0.36 | 0.42 |
| high | 28% | 0.33% | 0.30 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WAL@2005-06-30 | WAL | -0.054% | -4.6% | 2220 |
| DECK@2004-01-02 | DECK | -0.048% | -4.1% | 1004 |
| TDW@2004-01-02 | TDW | 0.048% | 4.1% | 77 |
| MVIS@2004-01-02 | MVIS | -0.044% | -3.8% | 183 |
| SCSS@2004-01-02 | SNBR | -0.043% | -3.7% | 1763 |
| SPWRA@2008-09-30 | SPWR | 0.043% | 3.7% | 1696 |
| FANG@2012-10-12 | FANG | -0.041% | -3.5% | 1342 |
| SM@2004-01-02 | SM | 0.038% | 3.2% | 2302 |
| CHWY@2019-06-14 | CHWY | 0.038% | 3.2% | 181 |
| CREE@2004-01-02 | CREE | 0.037% | 3.1% | 1320 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-03-31 | MVIS@2004-01-02 | MVIS | -0.00573 | 50.7% | -0.2904% | -2.5% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | -0.00563 | 47.1% | -0.2653% | -2.2% |  |
| 2018-06-12 | RH@2012-11-02 | RH | 0.00734 | 30.5% | 0.2242% | 1.9% |  |
| 2021-04-23 | MVIS@2004-01-02 | MVIS | -0.00535 | 36.8% | -0.1968% | -1.7% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00237 | 76.2% | -0.1804% | -1.5% |  |
| 2018-08-10 | RDFN@2017-07-28 | RDFN | -0.00778 | -22.4% | 0.1742% | 1.5% |  |
| 2015-10-22 | EVHC@2013-08-14 | EVHC | -0.00569 | -30.4% | 0.1729% | 1.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00249 | 68.6% | 0.1707% | 1.4% |  |
| 2012-11-12 | TIE@2004-01-02 | TIE | -0.00398 | 42.6% | -0.1694% | -1.4% |  |
| 2021-04-13 | DFBH@2018-05-24 | AHCO | -0.00803 | -19.7% | 0.1584% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: -48% of the gross P&L (11% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.44% against -0.45%).
- Against the market: long side 0.17% a year (Sharpe 0.08), short side -0.60% (Sharpe -0.28; positive = its names lagged the market); long share -38%. Raw: long 8.04%, short -8.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | -0.21% | -0.11 | 0.48 |
| mid | -12% | 0.06% | 0.04 | 0.43 |
| high | 66% | -0.30% | -0.40 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBF@2012-12-13 | PBF | 0.046% | -10.1% | 1964 |
| BKE@2004-01-02 | BKE | -0.046% | 10.0% | 2517 |
| CVI@2007-10-23 | CVI | 0.039% | -8.6% | 2517 |
| CTR@2004-01-02 | CATO | -0.039% | 8.5% | 2285 |
| URBN@2004-01-02 | URBN | -0.038% | 8.3% | 1251 |
| CAND@2004-01-02 | ICON | -0.037% | 8.1% | 1074 |
| COLM@2004-01-02 | COLM | -0.033% | 7.2% | 2501 |
| FIVE@2012-07-19 | FIVE | 0.032% | -7.1% | 2115 |
| ZUMZ@2005-05-06 | ZUMZ | -0.032% | 7.1% | 2517 |
| INSM@2004-01-02 | INSM | 0.031% | -6.9% | 2045 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00132 | 171.6% | -0.2271% | 5.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00092 | 168.1% | 0.1547% | -3.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00148 | 99.8% | 0.1476% | -3.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00126 | 114.4% | -0.1442% | 3.2% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00151 | 91.1% | -0.1377% | 3.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00140 | 92.6% | 0.1298% | -2.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00077 | 151.2% | 0.1162% | -2.6% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00186 | 59.8% | 0.1112% | -2.4% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | 0.00179 | -61.8% | -0.1105% | 2.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00092 | 119.6% | 0.1101% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.01 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **86,627**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
