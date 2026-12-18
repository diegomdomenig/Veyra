# r2_pr37_max_on_vs_id__id

Minus intraday MAX, not orthogonalised (control: the split without ⟂).

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.09 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.62 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2% / 12% / 0% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.63 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.17 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 10.1% |
| cost-model cost a year | 3.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.52% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.37 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.46 | 0.34 |
| residual Sharpe after momentum and reversal | 0.09 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.40 |
| rank IC x 100 | 0.16 | 0.11 |
| IC t-stat | 1.63 | 0.88 |
| P&L t-stat, gross, unsmoothed | 1.17 | 0.98 |
| Sharpe, gross, best-net half-life | 0.50 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.19 |
| best-net half-life | 5 | 5 |
| style R² | 0.35 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.53 | **0.09** | -0.01 | 0.36 | 0.36 |
| unsmoothed (h0) | 0.46 | -0.13 | 0.02 | 0.47 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.09 | -0.07 | -0.09 | 0.06 | 0.23 | -0.08 | -0.45 | 0.00 | -0.19 | 0.09 | 0.17 | 0.17 | 0.15 | 0.03 | 0.35 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | 0.46 | -2.03% | 2.94% | 23.3% |
| 2 | -0.31 | 0.53 | -0.70% | 1.63% | 13.0% |
| 5 | -0.23 | 0.50 | -0.48% | 1.27% | 10.1% |
| 10 | -0.28 | 0.35 | -0.58% | 1.06% | 8.4% |
| 20 | -0.43 | 0.09 | -0.93% | 0.88% | 7.0% |
| 40 | -0.60 | -0.19 | -1.44% | 0.73% | 5.8% |
| 60 | -0.70 | -0.34 | -1.77% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.15 | 0.17 | 0.17 | 0.19 | 0.14 | 0.11 | 0.10 | 0.09 | 0.06 | 0.07 | 0.01 | -0.01 | -0.01 | 0.00 | 0.01 | -0.03 | -0.04 | -0.08 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 1.53 | -0.03 | 1.53 | -1.07 | 1.77 | 0.56 |
| 2013 | 0.11 | -0.65 | -2.35 | -0.45 | -3.42 | -0.85 | -2.13 |
| 2014 | 0.46 | 0.83 | -0.67 | 0.68 | -1.72 | 0.37 | -0.86 |
| 2015 | 0.03 | 0.73 | -0.54 | 0.39 | -1.78 | 0.86 | -0.15 |
| 2016 | 0.50 | 0.87 | -0.26 | 0.81 | -1.06 | 0.65 | -0.25 |
| 2017 | 0.31 | -0.56 | -1.99 | -0.12 | -2.47 | -0.66 | -1.78 |
| 2018 | -0.51 | -1.86 | -3.10 | -1.84 | -3.96 | -1.59 | -2.54 |
| 2019 | 0.33 | 1.42 | 0.23 | 0.53 | -1.56 | 1.19 | 0.23 |
| 2020 | 0.28 | 1.22 | 0.85 | 1.34 | 0.80 | 1.21 | 0.87 |
| 2021 | -0.16 | 0.81 | -0.03 | 0.35 | -0.96 | 0.96 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.53

- Top 1% of name-days: -2% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.34% against 1.19%).
- Against the market: long side 0.69% a year (Sharpe 0.62), short side 0.54% (Sharpe 0.42; positive = its names lagged the market); long share 56%. Raw: long 8.52%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.53% | 0.56 | 0.34 |
| mid | 47% | 0.56% | 0.58 | 0.34 |
| high | 8% | 0.09% | 0.08 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.039% | 3.3% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.037% | -3.2% | 2014 |
| OSTK@2004-01-02 | OSTK | -0.035% | -2.9% | 2181 |
| PTCT@2013-06-20 | PTCT | 0.033% | 2.8% | 1826 |
| SRNE@2013-10-25 | SRNE | 0.030% | 2.6% | 885 |
| FOSL@2004-01-02 | FOSL | -0.029% | -2.4% | 2053 |
| ECYT@2011-02-04 |  | 0.027% | 2.3% | 985 |
| LXU@2004-01-02 | LXU | -0.026% | -2.2% | 1592 |
| SHAK@2015-01-30 | SHAK | -0.026% | -2.2% | 1491 |
| ECPG@2004-01-02 | ECPG | 0.025% | 2.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00090 | 281.1% | -0.2526% | -2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 230.9% | -0.2253% | -1.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00113 | 172.2% | -0.1943% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00093 | 193.5% | -0.1807% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1630% | 1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00050 | 295.4% | -0.1476% | -1.2% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00217 | 60.8% | -0.1318% | -1.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00143 | 87.7% | -0.1252% | -1.1% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00184 | 65.2% | -0.1201% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00076 | 151.2% | 0.1151% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: -10% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.33% against 1.16%).
- Against the market: long side 0.66% a year (Sharpe 0.53), short side 0.54% (Sharpe 0.38; positive = its names lagged the market); long share 55%. Raw: long 8.50%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.41% | 0.41 | 0.34 |
| mid | 56% | 0.65% | 0.63 | 0.34 |
| high | 8% | 0.09% | 0.07 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.037% | -3.2% | 2014 |
| TGI@2004-01-02 | TGI | 0.034% | 2.9% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.031% | -2.7% | 2181 |
| SRNE@2013-10-25 | SRNE | 0.029% | 2.5% | 885 |
| MWK@2019-06-12 | ATER | -0.027% | -2.3% | 169 |
| MGNX@2013-10-10 | MGNX | -0.027% | -2.3% | 1742 |
| GLNG@2004-01-02 | GLNG | 0.027% | 2.3% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.027% | 2.3% | 1826 |
| ECPG@2004-01-02 | ECPG | 0.025% | 2.1% | 2517 |
| SHAK@2015-01-30 | SHAK | -0.025% | -2.1% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00099 | 281.1% | -0.2775% | -2.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 230.9% | -0.2073% | -1.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00116 | 172.2% | -0.2004% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00094 | 193.5% | -0.1820% | -1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00085 | 171.6% | 0.1458% | 1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00044 | 295.4% | -0.1297% | -1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00097 | 121.7% | 0.1180% | 1.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00130 | 87.7% | -0.1142% | -1.0% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00198 | 55.7% | -0.1100% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00072 | 151.2% | 0.1094% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.19 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **18,090**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
