# r2_pa7_resid_on_id_split__tri_l0_w30

__tri_l0 with a 30-session kernel (plateau check).

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.13** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.80 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.15 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 15% / 8% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.69 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 11.8% |
| cost-model cost a year | 4.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 1.55% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.86 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.76 | 0.54 |
| residual Sharpe after momentum and reversal | 0.80 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 0.88 |
| rank IC x 100 | 0.06 | 0.05 |
| IC t-stat | 0.69 | 0.52 |
| P&L t-stat, gross, unsmoothed | 1.74 | 1.35 |
| Sharpe, gross, best-net half-life | 1.12 | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.13 | **0.80** | 0.05 | 0.31 | 0.29 |
| unsmoothed (h0) | 0.76 | 0.15 | 0.09 | 0.48 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.28 | 0.02 | -0.11 | 0.06 | 0.22 | 0.08 | -0.49 | 0.06 | -0.13 | -0.02 | 0.13 | 0.06 | 0.12 | 0.06 | 0.34 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.53 | 0.76 | -3.59% | 5.12% | 40.6% |
| 2 | -0.59 | 0.76 | -1.25% | 2.60% | 20.7% |
| 5 | -0.29 | 0.88 | -0.58% | 2.08% | 16.5% |
| 10 | -0.02 | 1.04 | -0.04% | 1.84% | 14.6% |
| 20 | 0.17 | 1.12 | 0.35% | 1.67% | 13.3% |
| 40 | 0.29 | 1.13 | 0.63% | 1.55% | 12.3% |
| 60 | 0.35 | 1.12 | 0.78% | 1.48% | 11.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.05 | 0.08 | 0.09 | 0.10 | 0.15 | 0.13 | 0.10 | 0.10 | 0.12 | 0.16 | 0.11 | 0.12 | 0.11 | 0.10 | 0.12 | 0.07 | 0.04 | 0.05 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 1.58 | 0.19 | 0.66 | -4.17 | 2.05 | 0.79 |
| 2013 | -0.02 | 0.58 | -0.90 | 0.98 | -4.42 | 0.70 | -0.59 |
| 2014 | 0.23 | -0.48 | -1.55 | 1.50 | -2.25 | -0.80 | -1.74 |
| 2015 | 0.02 | 1.08 | -0.13 | 0.58 | -3.41 | 0.81 | -0.27 |
| 2016 | -0.18 | 1.40 | 0.37 | -0.13 | -4.35 | 1.35 | 0.42 |
| 2017 | 0.29 | 0.95 | -0.43 | 0.99 | -3.66 | 1.13 | -0.07 |
| 2018 | 0.21 | 0.72 | -0.45 | 1.97 | -2.25 | 0.78 | -0.27 |
| 2019 | -0.21 | 2.39 | 1.13 | -0.40 | -4.08 | 2.24 | 1.11 |
| 2020 | 0.17 | 0.91 | 0.52 | 1.24 | 0.30 | 0.86 | 0.48 |
| 2021 | 0.24 | 3.23 | 2.52 | 1.15 | -1.07 | 3.11 | 2.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.13

- Top 1% of name-days: 60% of the gross P&L (15% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 2.40% against 2.42%).
- Against the market: long side 0.94% a year (Sharpe 0.72), short side 1.48% (Sharpe 1.26; positive = its names lagged the market); long share 39%. Raw: long 8.80%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.57% | 0.54 | 0.34 |
| mid | 36% | 0.87% | 0.87 | 0.34 |
| high | 41% | 0.98% | 0.97 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.058% | 2.4% | 892 |
| SRNE@2013-10-25 | SRNE | 0.053% | 2.2% | 803 |
| SGY@2004-01-02 | SGY | -0.051% | -2.1% | 1002 |
| INSM@2004-01-02 | INSM | 0.046% | 1.9% | 2010 |
| OCGN@2019-09-30 | OCGN | 0.040% | 1.7% | 183 |
| APPY@2007-08-28 | RIOT | 0.040% | 1.6% | 387 |
| FUV@2017-09-21 | FUV | 0.034% | 1.4% | 204 |
| PTCT@2013-06-20 | PTCT | 0.033% | 1.3% | 1800 |
| PBYI@2012-10-19 | PBYI | -0.032% | -1.3% | 1926 |
| CLVS@2011-11-16 | CLVS | -0.031% | -1.3% | 1856 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00110 | 295.4% | -0.3246% | -1.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00254 | 95.9% | 0.2437% | 1.0% |  |
| 2016-10-21 | SGY@2004-01-02 | SGY | 0.00673 | -35.0% | -0.2353% | -1.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00258 | 87.3% | 0.2248% | 0.9% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | 0.00498 | 42.9% | 0.2139% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00122 | 170.8% | 0.2083% | 0.9% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.00575 | -35.8% | 0.2060% | 0.9% |  |
| 2017-12-13 | TACX@2004-01-27 | HMNY | 0.00617 | -32.6% | -0.2015% | -0.8% |  |
| 2018-02-16 | APPY@2007-08-28 | RIOT | -0.00593 | -33.4% | 0.1980% | 0.8% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | -0.00398 | -48.6% | 0.1933% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.76

- Top 1% of name-days: 63% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.76% against 1.78%).
- Against the market: long side 0.82% a year (Sharpe 0.67), short side 0.96% (Sharpe 0.80; positive = its names lagged the market); long share 46%. Raw: long 8.70%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.13% | 0.13 | 0.33 |
| mid | 54% | 0.96% | 0.93 | 0.33 |
| high | 39% | 0.70% | 0.73 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCG@2004-01-02 | PCG | 0.028% | 1.6% | 2517 |
| FGEN@2014-11-14 | FGEN | -0.027% | -1.5% | 1522 |
| ATRA@2014-10-16 | ATRA | -0.026% | -1.4% | 1548 |
| KOP@2006-02-01 | KOP | 0.026% | 1.4% | 2517 |
| PLCE@2004-01-02 | PLCE | -0.025% | -1.4% | 2517 |
| AAVL@2014-07-31 | ADVM | 0.023% | 1.3% | 596 |
| BZH@2004-01-02 | BZH | 0.023% | 1.3% | 2262 |
| BAS@2005-12-09 | BAS | 0.022% | 1.2% | 1357 |
| INSM@2004-01-02 | INSM | 0.022% | 1.2% | 2005 |
| NAV@2004-01-02 | NAV | 0.021% | 1.2% | 2214 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00099 | 145.0% | 0.1440% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00074 | 170.8% | 0.1260% | 0.7% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00153 | 81.1% | -0.1244% | -0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00093 | 120.1% | -0.1122% | -0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00101 | 108.0% | -0.1086% | -0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00114 | 95.1% | -0.1084% | -0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00085 | 112.2% | -0.0957% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00048 | 193.5% | -0.0925% | -0.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00091 | 97.6% | 0.0889% | 0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00071 | 121.7% | 0.0869% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.18 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **21,324**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
