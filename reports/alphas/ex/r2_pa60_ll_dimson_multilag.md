# r2_pa60_ll_dimson_multilag

Dimson multi-lag catch-up: (f_ind + f_cl) / sd, f_A = sum over lags 2-4 of b_k x the aggregate's move of t-1, t-2, t-3 (industry and cluster, leave-one-out, net of market); b_k from a 252-session OLS refitted every 5 sessions, shrunk to the tier x sic2 median.

Family PX-A, catalogue idea PA60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.25** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.30 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.25 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 115% / 13% / -24% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.27 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | -14.86 |
| Sharpe, net, traded one session later | -1.55 |
| Sharpe, net of the cost model ($100M) | -4.66 |
| annual return, net of 5 bps | -3.06% |
| daily turnover | 18.2% |
| cost-model cost a year | 7.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -0.90% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.25 | -0.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.25 | -0.16 |
| residual Sharpe after momentum and reversal | -0.30 | -0.27 |
| Sharpe, gross, returns clipped at ±30% | -0.25 | -0.17 |
| rank IC x 100 | -0.01 | -0.01 |
| IC t-stat | -0.27 | -0.09 |
| P&L t-stat, gross, unsmoothed | -0.83 | -0.54 |
| Sharpe, gross, best-net half-life | -0.31 | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.84 | -1.67 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.25 | **-0.30** | -0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | -0.25 | -0.30 | -0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | -0.03 | -0.03 | 0.03 | -0.06 | 0.02 | -0.02 | -0.02 | 0.06 | 0.00 | -0.02 | 0.01 | -0.04 | -0.01 | 0.02 | -1.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -14.86 | -0.25 | -17.70% | 17.15% | 136.1% |
| 2 | -8.85 | -0.59 | -11.15% | 10.16% | 80.7% |
| 5 | -5.94 | -0.49 | -7.89% | 6.99% | 55.5% |
| 10 | -4.28 | -0.40 | -5.91% | 5.11% | 40.5% |
| 20 | -3.01 | -0.33 | -4.42% | 3.68% | 29.2% |
| 40 | -2.13 | -0.26 | -3.35% | 2.69% | 21.4% |
| 60 | -1.84 | -0.31 | -3.06% | 2.30% | 18.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.05 | -0.01 | 0.05 | -0.02 | 0.00 | 0.08 | 0.05 | -0.02 | 0.04 | 0.07 | -0.02 | -0.05 | -0.06 | 0.00 | 0.00 | -0.01 | -0.06 | 0.08 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | -0.42 | -18.22 | -0.42 | -18.22 | 0.25 | -1.77 |
| 2013 | -0.12 | -0.69 | -20.82 | -0.69 | -20.82 | -0.90 | -3.25 |
| 2014 | -0.01 | -0.56 | -16.91 | -0.56 | -16.91 | -0.46 | -1.65 |
| 2015 | -0.23 | -0.59 | -15.92 | -0.59 | -15.92 | 0.46 | -0.81 |
| 2016 | 0.12 | 0.21 | -14.36 | 0.21 | -14.36 | -0.44 | -1.93 |
| 2017 | -0.06 | -0.60 | -16.82 | -0.60 | -16.82 | -1.85 | -3.85 |
| 2018 | -0.06 | -1.05 | -16.14 | -1.05 | -16.14 | -0.04 | -1.76 |
| 2019 | -0.03 | -0.20 | -15.65 | -0.20 | -15.65 | 0.86 | -0.61 |
| 2020 | 0.12 | 0.10 | -9.13 | 0.10 | -9.13 | -2.12 | -3.34 |
| 2021 | 0.05 | 0.75 | -14.43 | 0.75 | -14.43 | 1.03 | -0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.25

- Top 1% of name-days: 115% of the gross P&L (13% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.29% against -0.30%).
- Against the market: long side 0.21% a year (Sharpe 0.24), short side -0.50% (Sharpe -0.60; positive = its names lagged the market); long share -69%. Raw: long 8.09%, short -8.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -69% | 0.21% | 0.25 | 0.33 |
| mid | 95% | -0.29% | -0.37 | 0.33 |
| high | 74% | -0.22% | -0.32 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.041% | -13.5% | 1613 |
| AVII@2004-01-02 | SRPT | -0.040% | 13.4% | 2146 |
| SGMS@2004-01-02 | SGMS | 0.039% | -13.0% | 2517 |
| WRLD@2004-01-02 | WRLD | -0.039% | 12.8% | 2489 |
| ANF@2004-01-02 | ANF | 0.036% | -11.8% | 2517 |
| TEN@2004-01-02 | TEN | 0.035% | -11.6% | 2075 |
| X@2004-01-02 | X | -0.035% | 11.6% | 2517 |
| RGEN@2004-01-02 | RGEN | 0.035% | -11.5% | 1774 |
| GES@2004-01-02 | GES | 0.033% | -11.0% | 2517 |
| CROX@2006-02-08 | CROX | -0.032% | 10.6% | 2494 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00175 | 170.8% | -0.2982% | 9.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00092 | 295.4% | 0.2732% | -9.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00134 | 193.5% | 0.2593% | -8.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00131 | 151.2% | -0.1980% | 6.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00119 | 124.5% | 0.1479% | -4.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00118 | 120.1% | -0.1417% | 4.7% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00208 | -68.0% | 0.1411% | -4.7% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | 0.00263 | -52.9% | -0.1390% | 4.6% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00174 | 72.0% | -0.1256% | 4.2% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00210 | -57.4% | -0.1204% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.10 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **90,281**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
