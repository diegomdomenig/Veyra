# r2_in27_stake_depletion__w126

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -DEP, carried (0 where no counted owner sold; no score where none counts); W = 126 sessions (variant a).

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.25** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.11 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.32 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -152% / 12% / -10% |
| rank IC (1 session ahead), mean | -0.0055 |
| IC information ratio, annualised | -1.63 |
| IC t-stat (Newey-West, 10 lags) | -5.13 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 22% |
| event IC (scored names only), mean / t-stat | -0.0023 / -2.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.78 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.57 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -1.16% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.03% / -0.55% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.25 | 0.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.25 | 0.00 |
| residual Sharpe after momentum and reversal | 0.11 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | -0.32 | -0.08 |
| rank IC x 100 | -0.55 | -0.70 |
| IC t-stat | -5.13 | -4.85 |
| P&L t-stat, gross, unsmoothed | -0.78 | 0.01 |
| Sharpe, gross, best-net half-life | -0.26 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 | -0.20 |
| best-net half-life | 10 | 5 |
| style R² | 0.74 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.25 | **0.11** | -0.40 | -0.00 | 0.67 |
| unsmoothed (h0) | -0.25 | 0.11 | -0.40 | -0.00 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.13 | -0.20 | -0.04 | 0.05 | -0.04 | -0.75 | 0.00 | -0.51 | -0.09 | 0.44 | 0.44 | 0.32 | 0.38 | -0.37 | 0.74 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | -0.25 | -1.26% | 0.46% | 3.6% |
| 2 | -0.54 | -0.27 | -1.21% | 0.37% | 2.9% |
| 5 | -0.52 | -0.26 | -1.17% | 0.34% | 2.7% |
| 10 | -0.51 | -0.26 | -1.16% | 0.31% | 2.5% |
| 20 | -0.52 | -0.28 | -1.17% | 0.29% | 2.3% |
| 40 | -0.53 | -0.30 | -1.21% | 0.28% | 2.2% |
| 60 | -0.55 | -0.32 | -1.26% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.55 | -0.56 | -0.56 | -0.56 | -0.55 | -0.56 | -0.55 | -0.55 | -0.55 | -0.55 | -0.54 | -0.54 | -0.55 | -0.55 | -0.55 | -0.55 | -0.55 | -0.55 | -0.55 | -0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | 0.81 | 0.34 | 0.81 | 0.34 | 0.66 | 0.29 |
| 2013 | -0.27 | 0.46 | -0.14 | 0.46 | -0.14 | 0.61 | 0.13 |
| 2014 | -0.64 | -1.32 | -1.87 | -1.32 | -1.87 | -1.31 | -1.73 |
| 2015 | -1.19 | -1.53 | -1.85 | -1.53 | -1.85 | -1.60 | -1.85 |
| 2016 | 0.30 | 2.44 | 2.08 | 2.44 | 2.08 | 2.28 | 2.00 |
| 2017 | -0.65 | -0.66 | -1.09 | -0.66 | -1.09 | -0.79 | -1.13 |
| 2018 | -0.71 | -1.05 | -1.40 | -1.05 | -1.40 | -1.10 | -1.38 |
| 2019 | -0.41 | 0.90 | 0.60 | 0.90 | 0.60 | 0.87 | 0.63 |
| 2020 | -1.17 | -1.26 | -1.46 | -1.26 | -1.46 | -1.23 | -1.39 |
| 2021 | -0.52 | -0.26 | -0.55 | -0.26 | -0.55 | -0.14 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.25

- Top 1% of name-days: -152% of the gross P&L (12% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -0.71% against -0.56%).
- Against the market: long side -0.04% a year (Sharpe -0.04), short side -0.50% (Sharpe -0.36; positive = its names lagged the market); long share 8%. Raw: long 7.82%, short -8.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -82% | 0.45% | 0.48 | 0.33 |
| mid | 141% | -0.79% | -0.68 | 0.34 |
| high | 40% | -0.22% | -0.24 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.048% | 8.7% | 985 |
| PVAC@2016-12-28 | PVAC | 0.037% | -6.6% | 440 |
| NVDA@2004-01-02 | NVDA | 0.035% | -6.4% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.034% | -6.1% | 2517 |
| MELI@2007-08-10 | MELI | 0.033% | -6.0% | 2481 |
| SCST@2004-01-02 | SAIA | -0.031% | 5.6% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.031% | 5.5% | 989 |
| BOOT@2014-10-30 | BOOT | -0.031% | 5.5% | 1471 |
| AVAN@2008-04-07 | CLDX | 0.030% | -5.4% | 921 |
| SGMS@2004-01-02 | SGMS | 0.029% | -5.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00107 | 295.4% | 0.3167% | -5.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00089 | 170.8% | -0.1517% | 2.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00172 | -87.3% | 0.1502% | -2.7% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00069 | 199.7% | -0.1378% | 2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00070 | 193.5% | 0.1347% | -2.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00092 | 145.0% | 0.1340% | -2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00077 | 171.6% | 0.1317% | -2.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00075 | 168.1% | -0.1257% | 2.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00104 | 120.1% | 0.1249% | -2.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00139 | -84.5% | 0.1171% | -2.1% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.46 | -0.55 | -0.60 |

## Trials

Trials in this window, every evaluation counted: **63,492**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
