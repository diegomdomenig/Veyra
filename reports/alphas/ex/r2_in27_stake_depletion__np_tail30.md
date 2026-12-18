# r2_in27_stake_depletion__np_tail30

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; numerator: sales without a 10b5-1 flag only; score -max(DEP - 0.3, 0), carried; W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.26** |
| Sharpe, gross, unsmoothed | -0.30 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.04 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.34 / -0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 500% / 24% / 211% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.69 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.94 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.99% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / -0.99% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.26 | -0.07 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | -0.30 | -0.07 |
| residual Sharpe after momentum and reversal | -0.04 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.34 | -0.16 |
| rank IC x 100 | 0.49 | 0.27 |
| IC t-stat | 2.69 | 2.04 |
| P&L t-stat, gross, unsmoothed | -0.94 | -0.23 |
| Sharpe, gross, best-net half-life | -0.26 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 | -0.30 |
| best-net half-life | 20 | 20 |
| style R² | 0.30 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.26 | **-0.04** | -0.20 | -0.02 | 0.25 |
| unsmoothed (h0) | -0.30 | -0.06 | -0.20 | -0.04 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.04 | -0.15 | -0.08 | 0.10 | -0.12 | -0.49 | 0.04 | -0.29 | -0.02 | 0.24 | 0.26 | 0.18 | 0.22 | -0.23 | 0.30 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | -0.30 | -1.25% | 0.45% | 3.6% |
| 2 | -0.62 | -0.29 | -1.15% | 0.36% | 2.8% |
| 5 | -0.59 | -0.28 | -1.08% | 0.32% | 2.6% |
| 10 | -0.57 | -0.27 | -1.04% | 0.30% | 2.4% |
| 20 | -0.55 | -0.26 | -0.99% | 0.28% | 2.2% |
| 40 | -0.56 | -0.27 | -0.99% | 0.26% | 2.1% |
| 60 | -0.57 | -0.28 | -1.00% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.49 | 0.51 | 0.52 | 0.53 | 0.51 | 0.51 | 0.48 | 0.50 | 0.49 | 0.50 | 0.52 | 0.53 | 0.53 | 0.53 | 0.54 | 0.54 | 0.56 | 0.55 | 0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 0.69 | 0.31 | 0.92 | 0.41 | 0.69 | 0.31 |
| 2013 | 0.37 | -0.27 | -0.75 | -0.27 | -0.88 | -0.27 | -0.75 |
| 2014 | 0.63 | 0.05 | -0.34 | 0.22 | -0.28 | 0.05 | -0.34 |
| 2015 | 0.61 | 1.37 | 1.03 | 1.02 | 0.60 | 1.37 | 1.03 |
| 2016 | -0.04 | 0.82 | 0.51 | 0.62 | 0.19 | 0.82 | 0.51 |
| 2017 | 0.65 | -1.46 | -1.89 | -1.47 | -2.04 | -1.46 | -1.89 |
| 2018 | 0.81 | -0.31 | -0.60 | -0.54 | -0.91 | -0.31 | -0.60 |
| 2019 | 0.51 | -0.25 | -0.52 | -0.86 | -1.22 | -0.25 | -0.52 |
| 2020 | 1.20 | -1.58 | -1.80 | -1.28 | -1.57 | -1.58 | -1.80 |
| 2021 | -0.44 | -0.58 | -0.80 | -0.46 | -0.74 | -0.58 | -0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.26

- Top 1% of name-days: 500% of the gross P&L (24% of the absolute contributions); top 10 names: 211%.
- Returns clipped at ±30%: gross Sharpe -0.34 (return a year -0.60% against -0.46%).
- Against the market: long side 0.52% a year (Sharpe 0.39), short side -0.99% (Sharpe -0.40; positive = its names lagged the market); long share -112%. Raw: long 8.39%, short -8.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | 0.12% | 0.12 | 0.25 |
| mid | 115% | -0.53% | -0.47 | 0.33 |
| high | 10% | -0.05% | -0.05 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | -0.120% | 25.8% | 1471 |
| APH@2004-01-02 | APH | -0.107% | 23.0% | 2517 |
| AYX@2017-03-24 | AYX | -0.103% | 22.3% | 946 |
| GPAC@2015-10-29 | PRPL | -0.102% | 22.0% | 442 |
| TTD@2016-09-21 | TTD | -0.100% | 21.5% | 1070 |
| MHO@2004-01-02 | MHO | -0.099% | 21.2% | 2517 |
| CDLX@2018-02-09 | CDLX | -0.097% | 20.9% | 588 |
| APPN@2017-05-25 | APPN | -0.087% | 18.7% | 861 |
| TXN@2004-01-02 | TXN | -0.085% | 18.3% | 2517 |
| INSP@2018-05-03 | INSP | -0.080% | 17.1% | 674 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00482 | -84.5% | 0.4071% | -8.8% | yes |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00610 | 57.2% | -0.3489% | 7.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00365 | -87.3% | 0.3187% | -6.9% | yes |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.00442 | 67.1% | -0.2968% | 6.4% |  |
| 2019-11-13 | CDLX@2018-02-09 | CDLX | -0.00685 | 42.9% | -0.2938% | 6.3% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00457 | -57.8% | 0.2638% | -5.7% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.00536 | 46.8% | -0.2507% | 5.4% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | -0.00376 | -63.6% | 0.2396% | -5.2% |  |
| 2021-02-02 | NABI@2004-01-02 | VXRT | -0.00459 | 49.8% | -0.2286% | 4.9% |  |
| 2020-03-04 | CDLX@2018-02-09 | CDLX | -0.00618 | -36.7% | 0.2267% | -4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.30

- Top 1% of name-days: 365% of the gross P&L (25% of the absolute contributions); top 10 names: 174%.
- Returns clipped at ±30%: gross Sharpe -0.38 (return a year -0.69% against -0.55%).
- Against the market: long side 0.36% a year (Sharpe 0.25), short side -0.93% (Sharpe -0.37; positive = its names lagged the market); long share -62%. Raw: long 8.23%, short -8.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | 0.06% | 0.06 | 0.25 |
| mid | 116% | -0.64% | -0.55 | 0.33 |
| high | -6% | 0.03% | 0.03 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AYX@2017-03-24 | AYX | -0.116% | 21.0% | 946 |
| GPAC@2015-10-29 | PRPL | -0.108% | 19.7% | 442 |
| APPN@2017-05-25 | APPN | -0.106% | 19.2% | 861 |
| APH@2004-01-02 | APH | -0.104% | 18.8% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.098% | 17.8% | 1471 |
| MHO@2004-01-02 | MHO | -0.096% | 17.4% | 2517 |
| TXN@2004-01-02 | TXN | -0.084% | 15.3% | 2517 |
| CDLX@2018-02-09 | CDLX | -0.083% | 15.1% | 588 |
| BBY@2004-01-02 | BBY | -0.083% | 15.0% | 2517 |
| RVLV@2019-06-07 | RVLV | -0.080% | 14.5% | 293 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00520 | -84.5% | 0.4398% | -8.0% | yes |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00610 | 57.2% | -0.3491% | 6.3% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.00486 | 67.1% | -0.3265% | 5.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00345 | -87.3% | 0.3010% | -5.5% | yes |
| 2019-08-07 | CBM@2004-01-02 | CBM | -0.00626 | 47.1% | -0.2951% | 5.4% |  |
| 2019-11-13 | CDLX@2018-02-09 | CDLX | -0.00645 | 42.9% | -0.2766% | 5.0% |  |
| 2016-03-17 | RSTI@2004-01-02 | RSTI | -0.00666 | 37.0% | -0.2467% | 4.5% |  |
| 2020-03-19 | TPX@2004-01-02 | TPX | -0.00634 | 38.9% | -0.2465% | 4.5% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | -0.00386 | -63.6% | 0.2457% | -4.5% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00425 | -57.8% | 0.2455% | -4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.39 | 0.63 |

## Trials

Trials in this window, every evaluation counted: **65,242**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
