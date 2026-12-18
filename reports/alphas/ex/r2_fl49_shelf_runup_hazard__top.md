# r2_fl49_shelf_runup_hazard__top

FL49 shelf run-up hazard: minus Open x 1[U in the top fifth]; Open = the firm's latest non-automatic shelf (S-3, F-3, known by 15:30) known in the last 252 sessions with no offering prospectus (424B2/4/5, no note programmes) known since; U = z over the universe of the industry-adjusted log return over the 63 sessions to t-1; others 0, sessions with no live name NaN.

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.41 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.40 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -66% / 49% / -115% |
| rank IC (1 session ahead), mean | -0.0089 |
| IC information ratio, annualised | -1.06 |
| IC t-stat (Newey-West, 10 lags) | -3.38 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0123 / -1.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | 1.04% |
| daily turnover | 7.3% |
| cost-model cost a year | 5.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / 1.81% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.49 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.26 | 0.42 |
| residual Sharpe after momentum and reversal | 0.41 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.60 |
| rank IC x 100 | -0.89 | -0.13 |
| IC t-stat | -3.38 | -0.69 |
| P&L t-stat, gross, unsmoothed | 0.83 | 1.29 |
| Sharpe, gross, best-net half-life | 0.35 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.31 |
| best-net half-life | 5 | 2 |
| style R² | 0.10 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.35 | **0.41** | -0.35 | 0.11 | 0.07 |
| unsmoothed (h0) | 0.26 | 0.24 | -0.35 | 0.28 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.04 | -0.12 | 0.03 | 0.00 | -0.04 | -0.24 | -0.06 | -0.06 | -0.11 | 0.07 | 0.11 | 0.17 | 0.12 | -0.07 | 0.10 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.26 | -1.38% | 3.04% | 24.1% |
| 2 | 0.11 | 0.35 | 0.75% | 1.34% | 10.7% |
| 5 | 0.17 | 0.35 | 1.04% | 0.91% | 7.3% |
| 10 | 0.07 | 0.24 | 0.45% | 0.71% | 5.7% |
| 20 | -0.12 | 0.03 | -0.64% | 0.58% | 4.6% |
| 40 | -0.29 | -0.14 | -1.47% | 0.50% | 4.0% |
| 60 | -0.35 | -0.19 | -1.64% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.89 | -0.82 | -0.79 | -0.74 | -0.78 | -0.74 | -0.72 | -0.75 | -0.70 | -0.77 | -0.74 | -0.81 | -0.79 | -0.67 | -0.59 | -0.74 | -0.82 | -0.78 | -0.84 | -0.84 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.13 | -1.61 | -1.85 | -1.69 | -2.31 | -1.61 | -1.85 |
| 2013 | -0.66 | -1.28 | -1.57 | -0.69 | -1.42 | -1.28 | -1.57 |
| 2014 | -1.13 | 0.22 | -0.00 | 0.43 | -0.09 | 0.22 | -0.00 |
| 2015 | -1.23 | 0.94 | 0.76 | 0.86 | 0.39 | 0.94 | 0.76 |
| 2016 | -0.57 | 0.57 | 0.37 | 0.32 | -0.15 | 0.57 | 0.37 |
| 2017 | -0.12 | 0.72 | 0.49 | -0.15 | -0.75 | 0.72 | 0.49 |
| 2018 | -0.59 | -1.42 | -1.61 | -1.39 | -1.82 | -1.42 | -1.61 |
| 2019 | -0.22 | 0.49 | 0.35 | -0.24 | -0.56 | 0.49 | 0.35 |
| 2020 | -0.61 | 1.44 | 1.28 | 1.69 | 1.33 | 1.44 | 1.28 |
| 2021 | -2.61 | 1.52 | 1.35 | 1.56 | 1.09 | 1.52 | 1.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.35

- Top 1% of name-days: -66% of the gross P&L (49% of the absolute contributions); top 10 names: -115%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 2.34% against 2.21%).
- Against the market: long side 0.41% a year (Sharpe 0.14), short side 1.81% (Sharpe 0.26; positive = its names lagged the market); long share 18%. Raw: long 8.27%, short -6.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 105% | 2.31% | 0.48 | 0.45 |
| mid | -67% | -1.48% | -0.38 | 0.31 |
| high | 62% | 1.37% | 0.50 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGI@2012-01-19 | REGI | -0.441% | -20.0% | 2056 |
| ENPH@2012-03-30 | ENPH | -0.437% | -19.8% | 947 |
| CTMX@2015-10-08 | CTMX | 0.400% | 18.1% | 904 |
| MRVL@2004-01-02 | MRVL | -0.320% | -14.5% | 2517 |
| AERI@2013-10-25 | AERI | -0.313% | -14.2% | 1681 |
| ITCI@2014-01-31 | ITCI | -0.313% | -14.2% | 1553 |
| STRP@2013-08-01 |  | -0.299% | -13.5% | 523 |
| AFFY@2006-12-15 | AFFY | -0.276% | -12.5% | 290 |
| GPRE@2006-03-15 | GPRE | -0.271% | -12.3% | 1827 |
| CLVS@2011-11-16 | CLVS | -0.265% | -12.0% | 1871 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.01686 | 193.5% | -3.2628% | -14.8% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.04008 | 67.1% | -2.6900% | -12.2% |  |
| 2018-11-06 | ASTM@2004-01-02 | VCEL | -0.05566 | 44.3% | -2.4647% | -11.2% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.03232 | -74.4% | 2.4038% | 10.9% |  |
| 2021-12-21 | CTMX@2015-10-08 | CTMX | -0.05658 | -40.0% | 2.2632% | 10.3% |  |
| 2019-05-01 | ENPH@2012-03-30 | ENPH | -0.06609 | 29.3% | -1.9353% | -8.8% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | -0.03466 | 47.3% | -1.6387% | -7.4% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.02392 | 64.4% | -1.5397% | -7.0% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | -0.03611 | 42.4% | -1.5327% | -7.0% |  |
| 2019-01-09 | SGH@2017-05-24 | SGH | -0.05670 | -25.0% | 1.4197% | 6.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: -48% of the gross P&L (51% of the absolute contributions); top 10 names: -79%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 2.24% against 1.91%).
- Against the market: long side 0.08% a year (Sharpe 0.03), short side 1.83% (Sharpe 0.24; positive = its names lagged the market); long share 4%. Raw: long 7.94%, short -6.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 159% | 3.03% | 0.54 | 0.45 |
| mid | -106% | -2.03% | -0.46 | 0.31 |
| high | 48% | 0.91% | 0.30 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.552% | -28.9% | 1553 |
| REGI@2012-01-19 | REGI | -0.414% | -21.7% | 2056 |
| CTMX@2015-10-08 | CTMX | 0.410% | 21.5% | 904 |
| OMI@2004-01-02 | OMI | -0.322% | -16.9% | 2367 |
| ENPH@2012-03-30 | ENPH | -0.318% | -16.7% | 947 |
| GPRE@2006-03-15 | GPRE | -0.305% | -16.0% | 1827 |
| ASTM@2004-01-02 | VCEL | -0.305% | -16.0% | 819 |
| P@2011-06-15 |  | -0.300% | -15.7% | 1593 |
| VNDA@2006-04-12 | VNDA | 0.300% | 15.7% | 2098 |
| CODX@2017-07-12 | CODX | 0.293% | 15.3% | 400 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.02724 | 193.5% | -5.2714% | -27.7% |  |
| 2018-11-06 | ASTM@2004-01-02 | VCEL | -0.07038 | 44.3% | -3.1165% | -16.4% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.05287 | 46.8% | -2.4762% | -13.0% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.03196 | -74.4% | 2.3763% | 12.5% |  |
| 2021-12-21 | CTMX@2015-10-08 | CTMX | -0.05937 | -40.0% | 2.3748% | 12.5% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.03895 | 59.0% | -2.2961% | -12.1% |  |
| 2014-12-10 | EGY@2004-07-21 | EGY | -0.11485 | -18.9% | 2.1761% | 11.4% |  |
| 2021-06-25 | IPOA@2017-09-29 | SPCE | -0.05126 | 38.9% | -1.9928% | -10.5% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.02766 | 64.4% | -1.7801% | -9.3% |  |
| 2020-03-16 | REGI@2012-01-19 | REGI | -0.06492 | -26.6% | 1.7267% | 9.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.78 | -0.76 | -0.88 |

## Trials

Trials in this window, every evaluation counted: **49,422**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
