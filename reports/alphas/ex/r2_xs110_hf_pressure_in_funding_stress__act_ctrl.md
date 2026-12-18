# r2_xs110_hf_pressure_in_funding_stress__act_ctrl

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; control: (a) with the all-ACT-filer pressure (OW46's __act, w = 10) as P.

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.42** |
| Sharpe, gross, unsmoothed | 1.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.65 / 1.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.50 / 1.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 16% / 3% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 3.99 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 3.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.90 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.64 |
| Sharpe, net, traded one session later | 0.69 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 2.09% |
| daily turnover | 6.8% |
| cost-model cost a year | 2.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.70% / 1.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.42 | 1.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.42 | 1.12 |
| residual Sharpe after momentum and reversal | 1.65 | 1.57 |
| Sharpe, gross, returns clipped at ±30% | 1.50 | 1.16 |
| rank IC x 100 | 0.44 | 0.53 |
| IC t-stat | 3.99 | 3.39 |
| P&L t-stat, gross, unsmoothed | 3.90 | 3.44 |
| Sharpe, gross, best-net half-life | 1.20 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.79 | 0.45 |
| best-net half-life | 40 | 40 |
| style R² | 0.14 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.42 | **1.65** | -0.01 | -0.18 | 0.05 |
| unsmoothed (h0) | 1.42 | 1.65 | -0.01 | -0.18 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.11 | 0.10 | 0.05 | -0.07 | 0.07 | 0.29 | 0.06 | 0.14 | 0.09 | -0.19 | -0.19 | -0.19 | -0.17 | 0.17 | 0.14 | 0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | 1.42 | -1.84% | 5.66% | 44.9% |
| 2 | 0.16 | 1.26 | 0.45% | 2.75% | 21.8% |
| 5 | 0.32 | 1.14 | 0.86% | 1.96% | 15.6% |
| 10 | 0.48 | 1.13 | 1.27% | 1.50% | 11.9% |
| 20 | 0.69 | 1.20 | 1.82% | 1.12% | 8.9% |
| 40 | 0.79 | 1.20 | 2.09% | 0.86% | 6.8% |
| 60 | 0.77 | 1.14 | 2.06% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.33 | 0.27 | 0.30 | 0.27 | 0.22 | 0.20 | 0.19 | 0.17 | 0.13 | 0.19 | 0.18 | 0.24 | 0.24 | 0.08 | -0.01 | -0.02 | 0.03 | -0.03 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 1.59 | -1.98 | 1.59 | -1.98 | 1.59 | 0.89 |
| 2013 | 0.08 | -0.51 | -4.62 | -0.51 | -4.62 | 0.42 | -0.35 |
| 2014 | 0.91 | 3.34 | 0.37 | 3.34 | 0.37 | 2.27 | 1.76 |
| 2015 | 0.89 | 2.50 | 0.61 | 2.50 | 0.61 | 2.11 | 1.72 |
| 2016 | 0.50 | 2.24 | 0.54 | 2.24 | 0.54 | 1.67 | 1.26 |
| 2017 | -0.29 | 0.27 | -2.45 | 0.27 | -2.45 | 0.24 | -0.29 |
| 2018 | 0.54 | 1.31 | -1.15 | 1.31 | -1.15 | 1.66 | 1.20 |
| 2019 | 0.55 | 2.09 | -0.23 | 2.09 | -0.23 | 0.71 | 0.20 |
| 2020 | 0.20 | 0.01 | -1.27 | 0.01 | -1.27 | 1.51 | 1.28 |
| 2021 | 0.76 | 2.21 | 0.50 | 2.21 | 0.50 | 0.18 | -0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.42

- Top 1% of name-days: 49% of the gross P&L (16% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.50 (return a year 4.15% against 4.07%).
- Against the market: long side 2.11% a year (Sharpe 1.13), short side 1.96% (Sharpe 0.96; positive = its names lagged the market); long share 52%. Raw: long 9.99%, short -5.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.36% | 0.89 | 0.38 |
| mid | 39% | 1.57% | 1.11 | 0.34 |
| high | 28% | 1.14% | 0.99 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.078% | 1.9% | 1570 |
| STRP@2013-08-01 |  | 0.050% | 1.2% | 560 |
| ARRY@2004-01-02 |  | -0.050% | -1.2% | 1017 |
| FPRX@2013-09-18 | FPRX | -0.048% | -1.2% | 1150 |
| ICPT@2012-10-11 | ICPT | 0.044% | 1.1% | 2006 |
| OPK@2007-06-13 | OPK | 0.044% | 1.1% | 1304 |
| DO@2004-01-02 | DO | -0.044% | -1.1% | 2034 |
| MGNX@2013-10-10 | MGNX | -0.044% | -1.1% | 1739 |
| AVII@2004-01-02 | SRPT | 0.043% | 1.1% | 2320 |
| BCRX@2004-01-02 | BCRX | 0.043% | 1.1% | 987 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00245 | 151.2% | 0.3702% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00148 | 230.9% | -0.3411% | -0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00182 | 172.2% | 0.3140% | 0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00232 | 112.4% | -0.2612% | -0.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00302 | 85.3% | -0.2578% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00127 | 193.5% | -0.2452% | -0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00197 | 120.1% | -0.2370% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00135 | 170.8% | 0.2303% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00198 | 112.2% | -0.2224% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00181 | 119.6% | 0.2166% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.51 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **73,089**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
