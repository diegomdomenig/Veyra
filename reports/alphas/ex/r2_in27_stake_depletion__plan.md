# r2_in27_stake_depletion__plan

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -DEP, carried (0 where no counted owner sold; no score where none counts); numerator: 10b5-1 plan sales only (doubt clause: the mirror of __np; denominator unchanged), W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.49** |
| Sharpe, gross, unsmoothed | -0.50 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.30 / -0.29 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.56 / -0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 11% / -9% |
| rank IC (1 session ahead), mean | -0.0037 |
| IC information ratio, annualised | -1.24 |
| IC t-stat (Newey-West, 10 lags) | -3.82 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 54% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.50 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.73 |
| Sharpe, net, traded one session later | -0.74 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | -1.50% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.24% / -0.75% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.49 | -0.26 |
| best-gross half-life | 10 | 0 |
| Sharpe, gross, unsmoothed | -0.50 | -0.26 |
| residual Sharpe after momentum and reversal | -0.30 | -0.23 |
| Sharpe, gross, returns clipped at ±30% | -0.56 | -0.31 |
| rank IC x 100 | -0.37 | -0.39 |
| IC t-stat | -3.82 | -3.35 |
| P&L t-stat, gross, unsmoothed | -1.50 | -0.81 |
| Sharpe, gross, best-net half-life | -0.49 | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 | -0.45 |
| best-net half-life | 10 | 2 |
| style R² | 0.66 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.49 | **-0.30** | -0.28 | -0.01 | 0.39 |
| unsmoothed (h0) | -0.50 | -0.29 | -0.29 | -0.02 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.11 | -0.27 | -0.05 | 0.02 | -0.13 | -0.55 | 0.03 | -0.54 | -0.00 | 0.48 | 0.46 | 0.39 | 0.42 | -0.44 | 0.66 | -1.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | -0.50 | -1.59% | 0.31% | 2.5% |
| 2 | -0.74 | -0.49 | -1.53% | 0.27% | 2.2% |
| 5 | -0.74 | -0.49 | -1.51% | 0.26% | 2.1% |
| 10 | -0.73 | -0.49 | -1.50% | 0.25% | 2.0% |
| 20 | -0.74 | -0.49 | -1.49% | 0.25% | 2.0% |
| 40 | -0.74 | -0.50 | -1.49% | 0.25% | 2.0% |
| 60 | -0.75 | -0.51 | -1.51% | 0.25% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.37 | -0.38 | -0.37 | -0.37 | -0.37 | -0.38 | -0.37 | -0.37 | -0.36 | -0.37 | -0.36 | -0.37 | -0.37 | -0.37 | -0.37 | -0.37 | -0.37 | -0.37 | -0.37 | -0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.34 | -0.06 | 0.31 | -0.14 | 0.34 | -0.06 |
| 2013 | 0.05 | -0.72 | -1.26 | -0.59 | -1.18 | -0.72 | -1.26 |
| 2014 | -0.75 | -1.74 | -2.12 | -1.71 | -2.14 | -1.74 | -2.12 |
| 2015 | -0.69 | -2.04 | -2.33 | -2.03 | -2.34 | -2.04 | -2.33 |
| 2016 | 0.40 | 2.33 | 2.07 | 2.36 | 2.07 | 2.33 | 2.07 |
| 2017 | -0.43 | -1.61 | -1.94 | -1.60 | -1.96 | -1.61 | -1.94 |
| 2018 | -0.53 | -0.99 | -1.27 | -1.01 | -1.32 | -0.99 | -1.27 |
| 2019 | -0.30 | 0.29 | 0.05 | 0.36 | 0.10 | 0.29 | 0.05 |
| 2020 | -1.04 | -1.77 | -1.94 | -1.80 | -1.98 | -1.77 | -1.94 |
| 2021 | -0.37 | 0.46 | 0.26 | 0.37 | 0.14 | 0.46 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.49

- Top 1% of name-days: -11% of the gross P&L (11% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe -0.56 (return a year -1.13% against -0.99%).
- Against the market: long side -0.24% a year (Sharpe -0.28), short side -0.75% (Sharpe -0.52; positive = its names lagged the market); long share 24%. Raw: long 7.62%, short -8.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | 0.02% | 0.03 | 0.31 |
| mid | 75% | -0.75% | -0.75 | 0.33 |
| high | 27% | -0.27% | -0.28 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.062% | -6.3% | 2285 |
| SIVB@2004-01-02 | SIVB | -0.044% | 4.5% | 2517 |
| MELI@2007-08-10 | MELI | 0.041% | -4.1% | 2501 |
| STMP@2004-01-02 |  | -0.041% | 4.1% | 2475 |
| WLL@2004-01-02 | WLL | 0.039% | -3.9% | 2077 |
| TWP@2004-01-02 | TREX | -0.038% | 3.9% | 2517 |
| AVII@2004-01-02 | SRPT | 0.036% | -3.6% | 2328 |
| AMAT@2004-01-02 | AMAT | 0.035% | -3.6% | 2517 |
| NBIX@2004-01-02 | NBIX | -0.034% | 3.4% | 2305 |
| IMMU@2004-01-02 |  | 0.033% | -3.3% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00113 | 295.4% | 0.3335% | -3.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00102 | 199.7% | 0.2039% | -2.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00084 | 170.8% | -0.1443% | 1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00094 | 145.0% | 0.1356% | -1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00118 | 103.9% | 0.1229% | -1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00085 | 134.8% | 0.1143% | -1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00063 | 172.2% | 0.1086% | -1.1% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00129 | -82.8% | 0.1068% | -1.1% | yes |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00096 | 106.0% | -0.1022% | 1.0% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00164 | 61.9% | 0.1013% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.50

- Top 1% of name-days: -11% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe -0.57 (return a year -1.16% against -1.03%).
- Against the market: long side -0.29% a year (Sharpe -0.33), short side -0.74% (Sharpe -0.50; positive = its names lagged the market); long share 28%. Raw: long 7.58%, short -8.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | 0.02% | 0.03 | 0.31 |
| mid | 77% | -0.79% | -0.78 | 0.33 |
| high | 26% | -0.26% | -0.28 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.063% | -6.1% | 2285 |
| SIVB@2004-01-02 | SIVB | -0.043% | 4.2% | 2517 |
| STMP@2004-01-02 |  | -0.042% | 4.1% | 2475 |
| MELI@2007-08-10 | MELI | 0.039% | -3.8% | 2481 |
| WLL@2004-01-02 | WLL | 0.039% | -3.8% | 2077 |
| TWP@2004-01-02 | TREX | -0.038% | 3.7% | 2517 |
| AMAT@2004-01-02 | AMAT | 0.035% | -3.4% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.033% | 3.2% | 2517 |
| NBIX@2004-01-02 | NBIX | -0.033% | 3.2% | 2285 |
| IMMU@2004-01-02 |  | 0.033% | -3.2% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00112 | 295.4% | 0.3306% | -3.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00099 | 199.7% | 0.1977% | -1.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00086 | 170.8% | -0.1475% | 1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00132 | 103.9% | 0.1373% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00091 | 145.0% | 0.1317% | -1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00093 | 134.8% | 0.1256% | -1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00065 | 172.2% | 0.1124% | -1.1% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00125 | -82.8% | 0.1039% | -1.0% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00083 | 121.7% | 0.1007% | -1.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00095 | 106.0% | -0.1004% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | -0.41 | -0.36 |

## Trials

Trials in this window, every evaluation counted: **64,059**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
