# r2_an79_sr_confirmed_move__unc_news

Contrast: unconfirmed leg on shocks with a non-analyst article known in d-1 .. d.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.68 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.78 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 136% / 26% / 21% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.93 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 1.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.20 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 5.6% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 0.81% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.67 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.34 | 0.34 |
| residual Sharpe after momentum and reversal | 0.68 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.70 |
| rank IC x 100 | 0.04 | 0.05 |
| IC t-stat | 0.93 | 1.12 |
| P&L t-stat, gross, unsmoothed | 1.20 | 1.16 |
| Sharpe, gross, best-net half-life | 0.74 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.34 |
| best-net half-life | 20 | 20 |
| style R² | 0.08 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.74 | **0.68** | -0.07 | 0.10 | 0.04 |
| unsmoothed (h0) | 0.34 | 0.19 | -0.04 | 0.30 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.17 | -0.05 | -0.02 | -0.00 | 0.12 | -0.12 | -0.13 | -0.02 | -0.11 | 0.07 | 0.09 | 0.09 | 0.09 | 0.02 | 0.08 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.34 | -2.16% | 3.70% | 29.4% |
| 2 | -0.14 | 0.39 | -0.66% | 2.19% | 17.4% |
| 5 | 0.13 | 0.60 | 0.49% | 1.51% | 12.0% |
| 10 | 0.29 | 0.73 | 0.84% | 1.04% | 8.2% |
| 20 | 0.33 | 0.74 | 0.77% | 0.71% | 5.6% |
| 40 | 0.17 | 0.55 | 0.35% | 0.52% | 4.1% |
| 60 | 0.03 | 0.39 | 0.06% | 0.45% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.02 | 0.01 | 0.01 | 0.00 | 0.03 | 0.06 | 0.00 | 0.04 | 0.06 | 0.05 | 0.04 | 0.06 | 0.05 | 0.04 | 0.03 | -0.00 | -0.04 | -0.02 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 1.55 | 1.18 | 0.11 | -0.68 | 1.55 | 1.18 |
| 2013 | -0.01 | 1.25 | 0.79 | -0.32 | -1.33 | 1.25 | 0.79 |
| 2014 | 0.01 | -0.34 | -0.90 | 0.22 | -0.88 | -0.34 | -0.90 |
| 2015 | -0.15 | -0.32 | -0.77 | -1.56 | -2.55 | -0.32 | -0.77 |
| 2016 | 0.01 | 0.26 | -0.18 | 0.58 | -0.17 | 0.26 | -0.18 |
| 2017 | 0.00 | -0.01 | -0.52 | 0.51 | -0.63 | -0.01 | -0.52 |
| 2018 | -0.18 | 0.18 | -0.28 | 0.24 | -0.63 | 0.18 | -0.28 |
| 2019 | 0.07 | 0.65 | 0.21 | 0.29 | -0.48 | 0.65 | 0.21 |
| 2020 | 0.23 | 1.56 | 1.27 | 0.19 | -0.27 | 1.56 | 1.27 |
| 2021 | 0.39 | 1.48 | 1.08 | 2.53 | 1.87 | 1.48 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.74

- Top 1% of name-days: 136% of the gross P&L (26% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.79% against 1.73%).
- Against the market: long side 0.95% a year (Sharpe 0.45), short side 0.81% (Sharpe 0.41; positive = its names lagged the market); long share 54%. Raw: long 8.78%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.14% | -0.12 | 0.15 |
| mid | 46% | 0.80% | 0.49 | 0.37 |
| high | 62% | 1.08% | 0.73 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNTA@2004-06-22 |  | 0.126% | 7.3% | 2224 |
| CRSP@2016-10-19 | CRSP | -0.115% | -6.6% | 894 |
| TSLA@2010-06-29 | TSLA | 0.096% | 5.5% | 2426 |
| UAUA@2006-02-02 | UAL | 0.089% | 5.1% | 2140 |
| W@2014-10-02 | W | 0.085% | 4.9% | 1528 |
| TLRY@2018-07-19 | TLRY | 0.082% | 4.7% | 576 |
| CLR@2007-05-15 | CLR | -0.079% | -4.5% | 2517 |
| GTT@2013-06-17 | GTT | 0.078% | 4.5% | 199 |
| RUN@2015-08-05 | RUN | -0.078% | -4.5% | 1093 |
| REGI@2012-01-19 | REGI | 0.078% | 4.5% | 2049 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-11 | MYOK@2015-10-29 | MYOK | 0.01022 | 58.6% | 0.5991% | 3.5% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00765 | 72.9% | 0.5577% | 3.2% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00857 | 64.4% | -0.5518% | -3.2% |  |
| 2020-01-08 | CLVS@2011-11-16 | CLVS | 0.01784 | 27.2% | 0.4855% | 2.8% |  |
| 2013-06-04 | ET@2012-03-22 | ET | 0.00876 | 52.4% | 0.4595% | 2.7% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | 0.00691 | 60.5% | 0.4180% | 2.4% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00498 | 83.9% | -0.4175% | -2.4% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00622 | 66.3% | 0.4123% | 2.4% |  |
| 2016-10-17 | PTCT@2013-06-20 | PTCT | -0.00968 | -39.9% | 0.3864% | 2.2% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00504 | 76.6% | -0.3857% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: 35% of the gross P&L (17% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.90% against 1.79%).
- Against the market: long side -0.53% a year (Sharpe -0.12), short side 2.42% (Sharpe 0.56; positive = its names lagged the market); long share -28%. Raw: long 7.25%, short -5.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -42% | -0.75% | -0.29 | 0.14 |
| mid | -32% | -0.57% | -0.15 | 0.36 |
| high | 174% | 3.11% | 0.91 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | -0.371% | -20.7% | 72 |
| SNTA@2007-02-06 | MDGL | -0.248% | -13.8% | 84 |
| XHR@2015-02-04 | XHR | 0.232% | 13.0% | 98 |
| EBS@2006-11-15 | EBS | -0.225% | -12.6% | 53 |
| PTCT@2013-06-20 | PTCT | 0.217% | 12.1% | 308 |
| WBMD@2005-09-29 | WBMD | 0.213% | 11.9% | 326 |
| EDIT@2016-02-03 | EDIT | 0.197% | 11.0% | 119 |
| HZNP@2011-07-28 | HZNP | 0.193% | 10.8% | 399 |
| CRSP@2016-10-19 | CRSP | -0.193% | -10.8% | 165 |
| GTT@2013-06-17 | GTT | 0.191% | 10.6% | 53 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.03452 | -62.2% | -2.1453% | -12.0% |  |
| 2016-04-13 | CONN@2004-01-02 | CONN | 0.11085 | 16.7% | 1.8508% | 10.3% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | 0.03383 | 51.9% | 1.7543% | 9.8% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | -0.03361 | 44.9% | -1.5087% | -8.4% |  |
| 2012-01-10 | WBMD@2005-09-29 | WBMD | -0.05126 | -28.5% | 1.4625% | 8.2% |  |
| 2016-10-17 | PTCT@2013-06-20 | PTCT | -0.03545 | -39.9% | 1.4157% | 7.9% |  |
| 2016-04-21 | HZNP@2011-07-28 | HZNP | 0.13797 | 9.5% | 1.3167% | 7.4% |  |
| 2020-07-14 | RUN@2015-08-05 | RUN | -0.10737 | 12.3% | -1.3166% | -7.4% |  |
| 2021-04-19 | EBS@2006-11-15 | EBS | 0.10321 | -12.6% | -1.2987% | -7.3% |  |
| 2020-05-29 | ARVN@2018-09-27 | ARVN | 0.05002 | -25.8% | -1.2915% | -7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.01 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **94,523**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
