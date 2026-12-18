# r2_fs78_opinc_reclass_shift__down_res

Downward leg residualised among event names on operating margin, its 252-session change and (op_income - pretax_income) / revenue.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.26 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.39 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 351% / 47% / 90% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.19 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0108 / 1.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / 0.05% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 61% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.39 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.25 | 0.18 |
| residual Sharpe after momentum and reversal | 0.26 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.47 |
| rank IC x 100 | 0.04 | 0.13 |
| IC t-stat | 0.19 | 0.71 |
| P&L t-stat, gross, unsmoothed | 0.79 | 0.56 |
| Sharpe, gross, best-net half-life | 0.33 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **0.26** | 0.06 | 0.05 | 0.01 |
| unsmoothed (h0) | 0.25 | 0.29 | -0.01 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | -0.07 | 0.03 | -0.01 | 0.00 | 0.07 | -0.04 | 0.02 | 0.06 | -0.07 | 0.00 | 0.04 | 0.05 | 0.02 | 0.03 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.25 | 0.18% | 0.55% | 4.3% |
| 2 | 0.11 | 0.29 | 0.40% | 0.44% | 3.5% |
| 5 | 0.15 | 0.31 | 0.53% | 0.39% | 3.1% |
| 10 | 0.09 | 0.24 | 0.32% | 0.37% | 2.9% |
| 20 | 0.07 | 0.23 | 0.27% | 0.35% | 2.8% |
| 40 | 0.11 | 0.26 | 0.41% | 0.33% | 2.6% |
| 60 | 0.18 | 0.33 | 0.65% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.07 | 0.09 | 0.09 | 0.16 | 0.11 | 0.11 | 0.10 | 0.10 | 0.19 | 0.12 | 0.15 | 0.18 | 0.13 | 0.18 | 0.15 | 0.21 | 0.20 | 0.15 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.22 | 0.01 | -0.21 | 0.21 | -0.07 | 0.01 | -0.21 |
| 2014 | 0.66 | 1.62 | 1.40 | 0.94 | 0.62 | 1.62 | 1.40 |
| 2015 | -0.24 | -0.82 | -1.03 | -0.23 | -0.50 | -0.82 | -1.03 |
| 2016 | 0.02 | 1.53 | 1.35 | 1.90 | 1.69 | 1.53 | 1.35 |
| 2017 | -0.84 | 1.28 | 1.08 | 0.49 | 0.23 | 1.28 | 1.08 |
| 2018 | -0.61 | 1.39 | 1.20 | 1.19 | 0.94 | 1.39 | 1.20 |
| 2019 | 1.21 | 0.76 | 0.62 | -0.43 | -0.62 | 0.76 | 0.62 |
| 2020 | 0.56 | -0.87 | -0.98 | 0.20 | 0.01 | -0.87 | -0.98 |
| 2021 | -0.22 | 0.02 | -0.12 | -1.22 | -1.38 | 0.02 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: 351% of the gross P&L (47% of the absolute contributions); top 10 names: 90%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.37% against 1.18%).
- Against the market: long side 1.11% a year (Sharpe 0.33), short side 0.05% (Sharpe 0.02; positive = its names lagged the market); long share 96%. Raw: long 7.80%, short -6.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.69% | 0.29 | 0.29 |
| mid | -3% | -0.04% | -0.02 | 0.28 |
| high | 45% | 0.53% | 0.23 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | -0.806% | -68.2% | 336 |
| AQUA@2017-11-02 | AQUA | 0.422% | 35.7% | 769 |
| DAR@2004-01-02 | DAR | 0.422% | 35.7% | 2226 |
| PH@2004-01-02 | PH | 0.361% | 30.6% | 2226 |
| ENDP@2004-01-02 | ENDP | -0.334% | -28.3% | 1636 |
| SGMS@2004-01-02 | SGMS | 0.332% | 28.1% | 2226 |
| COHU@2004-01-02 | COHU | 0.332% | 28.1% | 775 |
| BEAT@2008-03-19 |  | 0.327% | 27.7% | 1006 |
| VVI@2004-01-02 | VVI | 0.318% | 26.9% | 2219 |
| REZI@2018-10-29 | REZI | -0.312% | -26.4% | 103 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-23 | BLNK@2018-02-14 | BLNK | -0.03963 | 48.3% | -1.9141% | -16.2% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | 0.03283 | 54.5% | 1.7880% | 15.1% |  |
| 2020-03-24 | JBLU@2004-01-02 | JBLU | 0.03701 | 37.0% | 1.3705% | 11.6% |  |
| 2019-08-14 | MYGN@2004-01-02 | MYGN | 0.03172 | -42.8% | -1.3565% | -11.5% |  |
| 2020-11-16 | BLNK@2018-02-14 | BLNK | -0.04324 | 25.7% | -1.1100% | -9.4% |  |
| 2021-01-28 | ZYME@2017-04-28 | ZYME | 0.04740 | -21.7% | -1.0295% | -8.7% |  |
| 2020-03-19 | PETQ@2017-07-21 | PETQ | 0.03570 | 28.0% | 1.0006% | 8.5% |  |
| 2020-11-19 | BLNK@2018-02-14 | BLNK | -0.04098 | 24.1% | -0.9871% | -8.4% |  |
| 2020-11-20 | BLNK@2018-02-14 | BLNK | -0.04038 | 23.6% | -0.9534% | -8.1% |  |
| 2018-02-12 | CSRA@2015-11-30 | CSRA | 0.02934 | 31.1% | 0.9111% | 7.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: 491% of the gross P&L (51% of the absolute contributions); top 10 names: 231%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 1.09% against 0.92%).
- Against the market: long side 1.55% a year (Sharpe 0.47), short side -0.64% (Sharpe -0.28; positive = its names lagged the market); long share 171%. Raw: long 8.25%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 101% | 0.93% | 0.36 | 0.27 |
| mid | -8% | -0.07% | -0.03 | 0.25 |
| high | 6% | 0.06% | 0.03 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BEAT@2008-03-19 | BEAT | 0.536% | 58.2% | 880 |
| PDX@2004-01-02 | MD | 0.514% | 55.9% | 2013 |
| COH@2004-01-02 | TPR | -0.409% | -44.4% | 2013 |
| CXO@2007-08-03 |  | 0.354% | 38.5% | 1884 |
| CELH@2017-05-24 | CELH | 0.312% | 33.9% | 190 |
| DAR@2004-01-02 | DAR | 0.287% | 31.2% | 2013 |
| TPLM@2010-11-05 | TPLM | -0.287% | -31.2% | 375 |
| SGMS@2004-01-02 | SGMS | 0.279% | 30.3% | 2013 |
| ZYME@2017-04-28 | ZYME | 0.269% | 29.3% | 485 |
| NBR@2004-01-02 | NBR | 0.268% | 29.1% | 1684 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-09 | EB@2018-09-20 | EB | 0.04428 | 32.2% | 1.4264% | 15.5% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.03097 | -45.8% | -1.4198% | -15.4% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | -0.03772 | 37.1% | -1.4008% | -15.2% |  |
| 2021-07-28 | TLRY@2018-07-19 | TLRY | -0.04479 | 25.8% | -1.1540% | -12.6% |  |
| 2020-03-13 | WPXw@2011-12-12 | WPX | 0.03062 | 36.0% | 1.1007% | 12.0% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.02844 | 37.4% | 1.0648% | 11.6% |  |
| 2021-01-28 | ZYME@2017-04-28 | ZYME | 0.04708 | -21.7% | -1.0226% | -11.1% |  |
| 2020-08-06 | ASPS@2009-08-10 | ASPS | 0.03224 | -30.5% | -0.9822% | -10.7% |  |
| 2020-03-24 | JBLU@2004-01-02 | JBLU | 0.02597 | 37.0% | 0.9614% | 10.5% |  |
| 2021-06-09 | CCC@2018-11-02 | CLVT | 0.04618 | -19.6% | -0.9048% | -9.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.23 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **40,448**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
