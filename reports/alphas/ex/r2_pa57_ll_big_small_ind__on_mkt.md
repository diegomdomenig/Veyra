# r2_pa57_ll_big_small_ind__on_mkt

PA57's overnight leg alone: gamma x the leaders' overnight residual into t / sd, market + style.

Family PX-A, catalogue idea PA57; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.14 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.07 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -6% / 11% / 128% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.94 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.82 |
| Sharpe, net, traded one session later | -1.08 |
| Sharpe, net of the cost model ($100M) | -3.04 |
| annual return, net of 5 bps | -2.03% |
| daily turnover | 13.5% |
| cost-model cost a year | 6.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.08% / 0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.94.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.09 | 0.16 |
| residual Sharpe after momentum and reversal | 0.14 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.15 |
| rank IC x 100 | 0.05 | 0.06 |
| IC t-stat | 0.48 | 0.47 |
| P&L t-stat, gross, unsmoothed | 0.28 | 0.52 |
| Sharpe, gross, best-net half-life | -0.03 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.94 | -0.92 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.09 | **0.14** | -0.02 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.09 | 0.14 | -0.02 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.06 | 0.17 | 0.01 | -0.04 | 0.04 | 0.21 | 0.10 | 0.13 | -0.02 | -0.12 | -0.15 | -0.14 | -0.15 | 0.16 | 0.09 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.82 | 0.09 | -15.29% | 15.24% | 120.9% |
| 2 | -4.16 | -0.03 | -10.18% | 9.86% | 78.3% |
| 5 | -2.88 | -0.11 | -7.00% | 6.49% | 51.5% |
| 10 | -2.14 | -0.16 | -5.14% | 4.51% | 35.8% |
| 20 | -1.63 | -0.21 | -3.81% | 3.07% | 24.3% |
| 40 | -1.10 | -0.05 | -2.46% | 2.09% | 16.6% |
| 60 | -0.94 | -0.03 | -2.03% | 1.71% | 13.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.03 | -0.12 | 0.12 | -0.14 | -0.02 | 0.06 | -0.06 | 0.01 | 0.04 | 0.12 | 0.02 | 0.04 | -0.22 | 0.02 | 0.07 | 0.05 | -0.18 | 0.06 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | -0.57 | -10.49 | -0.57 | -10.49 | -0.08 | -1.16 |
| 2013 | 0.01 | 0.11 | -14.06 | 0.11 | -14.06 | -0.35 | -1.63 |
| 2014 | 0.25 | 0.37 | -9.02 | 0.37 | -9.02 | -0.09 | -0.96 |
| 2015 | 0.60 | 1.47 | -7.05 | 1.47 | -7.05 | -0.02 | -1.04 |
| 2016 | -0.27 | -0.84 | -8.52 | -0.84 | -8.52 | 0.95 | -0.09 |
| 2017 | -0.19 | -1.19 | -10.13 | -1.19 | -10.13 | -0.20 | -1.13 |
| 2018 | 0.46 | 0.71 | -7.67 | 0.71 | -7.67 | -0.00 | -1.10 |
| 2019 | 0.38 | 1.09 | -7.51 | 1.09 | -7.51 | 0.73 | -0.11 |
| 2020 | -0.14 | 0.30 | -2.89 | 0.30 | -2.89 | -0.32 | -0.89 |
| 2021 | -0.42 | -0.73 | -8.20 | -0.73 | -8.20 | -0.99 | -1.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.09

- Top 1% of name-days: -6% of the gross P&L (11% of the absolute contributions); top 10 names: 128%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.15% against 0.19%).
- Against the market: long side 0.74% a year (Sharpe 0.42), short side -0.55% (Sharpe -0.33; positive = its names lagged the market); long share 402%. Raw: long 8.62%, short -8.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.01% | -0.01 | 0.48 |
| mid | -36% | -0.07% | -0.06 | 0.43 |
| high | 143% | 0.28% | 0.53 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.047% | 24.2% | 1347 |
| SAVE@2011-05-26 | SAVE | 0.044% | 22.8% | 2285 |
| NTGR@2004-01-02 | NTGR | 0.044% | 22.8% | 2517 |
| VECO@2004-01-02 | VECO | -0.042% | -21.8% | 2517 |
| UBNT@2011-10-14 | UI | -0.042% | -21.6% | 2003 |
| INGN@2014-02-14 | INGN | 0.041% | 21.2% | 1459 |
| ZUMZ@2005-05-06 | ZUMZ | 0.040% | 20.6% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.039% | 20.2% | 1680 |
| EBIX@2004-01-02 | EBIX | 0.038% | 19.8% | 2517 |
| UIS@2004-01-02 | UIS | 0.038% | 19.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00163 | 193.5% | 0.3153% | 16.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00169 | 170.8% | 0.2886% | 15.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00097 | 230.9% | -0.2251% | -11.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00147 | 151.2% | -0.2220% | -11.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00124 | 168.1% | -0.2080% | -10.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00155 | 124.5% | -0.1934% | -10.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00148 | 130.0% | 0.1931% | 10.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00162 | 96.0% | -0.1557% | -8.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00165 | 91.1% | -0.1503% | -7.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00051 | 295.4% | -0.1502% | -7.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.11 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **85,535**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
