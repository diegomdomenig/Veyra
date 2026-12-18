# r2_fc10_cash_vs_accrual_growth__ctrl_rev21_h2_n50

Control on the __h2_n50 book: minus the 21-session log return through t - 1 (1-month reversal).

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.42** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.43 / -0.24 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.42 / -0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 148% / 20% / 6% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.32 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.42 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.60 |
| Sharpe, net, traded one session later | -0.86 |
| Sharpe, net of the cost model ($100M) | -3.86 |
| annual return, net of 5 bps | -1.47% |
| daily turnover | 18.8% |
| cost-model cost a year | 12.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / 0.04% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.38.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.22 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.14 | -0.11 |
| residual Sharpe after momentum and reversal | 0.43 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.22 |
| rank IC x 100 | -0.14 | -0.37 |
| IC t-stat | -0.32 | -0.80 |
| P&L t-stat, gross, unsmoothed | -0.42 | -0.33 |
| Sharpe, gross, best-net half-life | 0.42 | -0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 | -0.66 |
| best-net half-life | 10 | 40 |
| style R² | 0.15 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.42 | **0.43** | -0.16 | 0.11 | 0.12 |
| unsmoothed (h0) | -0.14 | -0.24 | -0.01 | 0.08 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.20 | -0.03 | -0.07 | 0.07 | 0.09 | -0.25 | -0.17 | -0.07 | -0.18 | 0.16 | 0.15 | 0.12 | 0.09 | -0.10 | 0.15 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.76 | -0.14 | -4.16% | 3.78% | 30.0% |
| 2 | -1.14 | 0.08 | -2.34% | 2.44% | 19.4% |
| 5 | -1.09 | -0.06 | -2.56% | 2.33% | 18.5% |
| 10 | -0.60 | 0.42 | -1.47% | 2.36% | 18.8% |
| 20 | -0.75 | 0.14 | -2.04% | 2.21% | 17.5% |
| 40 | -0.65 | -0.38 | -1.86% | 0.52% | 4.1% |
| 60 | -0.86 | -0.60 | -2.40% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.87 | -0.82 | 0.04 | -0.79 | -0.45 | -0.65 | -0.89 | -0.00 | -0.01 | -0.64 | -0.31 | -0.54 | -0.93 | -0.57 | -0.52 | -0.17 | -0.15 | 0.50 | -0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 3.08 | 2.22 | 0.91 | 1.49 | -0.00 | 2.22 | 0.91 |
| 2013 | 1.33 | 1.18 | -0.58 | 0.51 | -2.29 | 1.18 | -0.58 |
| 2014 | -0.29 | -0.13 | -1.39 | -0.53 | -2.22 | -0.13 | -1.39 |
| 2015 | -1.33 | -0.64 | -1.61 | -1.61 | -3.44 | -0.64 | -1.61 |
| 2016 | -1.11 | -0.64 | -1.71 | -1.19 | -2.62 | -0.64 | -1.71 |
| 2017 | -1.65 | 0.24 | -1.04 | -0.87 | -3.08 | 0.24 | -1.04 |
| 2018 | 1.82 | -0.01 | -1.09 | 1.67 | 0.10 | -0.01 | -1.09 |
| 2019 | -0.30 | 1.00 | -0.25 | -0.36 | -2.34 | 1.00 | -0.25 |
| 2020 | -0.39 | 0.95 | 0.37 | -0.25 | -1.30 | 0.95 | 0.37 |
| 2021 | -1.50 | 0.78 | -0.26 | -0.07 | -1.54 | 0.78 | -0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.42

- Top 1% of name-days: 148% of the gross P&L (20% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.02% against 1.03%).
- Against the market: long side 0.99% a year (Sharpe 0.56), short side 0.04% (Sharpe 0.02; positive = its names lagged the market); long share 96%. Raw: long 4.01%, short -2.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 0.67% | 0.54 | 0.17 |
| mid | 49% | 0.51% | 0.41 | 0.18 |
| high | -14% | -0.15% | -0.12 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KNDI@2008-03-18 | KNDI | 0.081% | 7.8% | 282 |
| YELL@2004-01-02 | YRCW | 0.080% | 7.8% | 458 |
| VDSI@2004-01-02 | OSPN | 0.074% | 7.2% | 527 |
| MTSI@2012-03-15 | MTSI | 0.072% | 7.0% | 308 |
| ASF@2004-01-02 | NSP | -0.070% | -6.8% | 766 |
| CNC@2004-01-02 | CNC | 0.062% | 6.0% | 778 |
| ADXS@2013-10-17 | ADXS | -0.061% | -6.0% | 43 |
| LXU@2004-01-02 | LXU | -0.061% | -5.9% | 398 |
| ANAC@2010-11-24 | ANAC | -0.060% | -5.8% | 197 |
| GEB@2004-01-02 | INO | -0.059% | -5.7% | 410 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-12-13 | YELL@2004-01-02 | YRCW | 0.02063 | 24.9% | 0.5137% | 5.0% |  |
| 2020-04-30 | PI@2016-07-21 | PI | -0.06006 | -7.8% | 0.4661% | 4.5% |  |
| 2012-10-31 | RVBD@2006-09-21 | RVBD | -0.02472 | -18.3% | 0.4535% | 4.4% |  |
| 2015-04-08 | ADXS@2013-10-17 | ADXS | -0.02516 | 17.6% | -0.4430% | -4.3% |  |
| 2014-10-28 | CLNE@2007-05-25 | CLNE | 0.03212 | 13.7% | 0.4400% | 4.3% |  |
| 2015-02-03 | AMCC@2004-01-02 | AMCC | 0.04436 | 9.7% | 0.4280% | 4.2% |  |
| 2015-04-08 | SGNT@2011-04-20 | SGNT | 0.04000 | 10.6% | 0.4237% | 4.1% |  |
| 2014-04-08 | CHS@2004-01-02 | CHS | 0.04353 | 8.4% | 0.3672% | 3.6% |  |
| 2015-10-28 | CEMP@2012-02-03 | CEMP | 0.02091 | 17.1% | 0.3580% | 3.5% |  |
| 2016-10-27 | DGI@2009-05-14 | DGI | 0.05116 | -7.0% | -0.3558% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: 43% of the gross P&L (15% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.31% against -0.33%).
- Against the market: long side 0.37% a year (Sharpe 0.22), short side -0.71% (Sharpe -0.44; positive = its names lagged the market); long share -111%. Raw: long 0.91%, short -1.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -56% | 0.19% | 0.15 | 0.07 |
| mid | -2% | 0.01% | 0.01 | 0.07 |
| high | 158% | -0.52% | -0.47 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRAY@2004-01-02 | CRAY | -0.196% | 59.1% | 47 |
| GTIV@2004-01-02 | GTIV | -0.107% | 32.1% | 8 |
| CLSK@2020-01-24 | CLSK | 0.104% | -31.2% | 4 |
| CNC@2004-01-02 | CNC | 0.090% | -27.0% | 58 |
| CRBP@2015-04-16 | CRBP | 0.080% | -24.0% | 21 |
| OYOG@2004-01-02 | GEOS | -0.074% | 22.4% | 22 |
| FARO@2004-01-02 | FARO | 0.071% | -21.3% | 70 |
| COTY@2013-06-13 | COTY | -0.070% | 21.0% | 36 |
| PI@2016-07-21 | PI | 0.067% | -20.2% | 25 |
| ATHN@2007-09-20 | ATHN | -0.065% | 19.5% | 25 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-02-16 | CRAY@2004-01-02 | CRAY | -0.07278 | 19.7% | -1.4304% | 43.1% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.01600 | 61.9% | -0.9908% | 29.9% |  |
| 2021-02-18 | CLSK@2020-01-24 | CLSK | 0.03238 | 25.9% | 0.8376% | -25.3% |  |
| 2015-10-28 | MXIM@2004-01-02 | MXIM | -0.06891 | 9.3% | -0.6380% | 19.2% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.01005 | 51.3% | 0.5154% | -15.5% |  |
| 2014-10-28 | CLNE@2007-05-25 | CLNE | 0.03733 | 13.7% | 0.5114% | -15.4% |  |
| 2014-02-18 | CRAY@2004-01-02 | CRAY | 0.03693 | -13.6% | -0.5026% | 15.2% |  |
| 2020-04-30 | PI@2016-07-21 | PI | -0.06006 | -7.8% | 0.4661% | -14.1% |  |
| 2018-02-12 | CSRA@2015-11-30 | CSRA | -0.01501 | 31.1% | -0.4660% | 14.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00483 | 95.9% | 0.4631% | -14.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.20 | -0.50 | -0.91 |

## Trials

Trials in this window, every evaluation counted: **50,822**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
