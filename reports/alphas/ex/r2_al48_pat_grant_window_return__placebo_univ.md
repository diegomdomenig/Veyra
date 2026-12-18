# r2_al48_pat_grant_window_return__placebo_univ

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 26 weeks; the whole universe as the zero-score control group; PLACEBO: the company's non-grant Tuesdays in place of its grant weeks.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.11 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.34 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -77% / 12% / 16% |
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 1.13 |
| IC t-stat (Newey-West, 10 lags) | 3.58 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | 0.0055 / 3.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.56% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.20 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.13 | 0.03 |
| residual Sharpe after momentum and reversal | 0.11 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.18 |
| rank IC x 100 | 0.53 | 0.55 |
| IC t-stat | 3.58 | 3.09 |
| P&L t-stat, gross, unsmoothed | 0.43 | 0.10 |
| Sharpe, gross, best-net half-life | 0.37 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.86 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.37 | **0.11** | 0.73 | -0.02 | 0.88 |
| unsmoothed (h0) | 0.13 | 0.02 | 0.55 | -0.19 | 0.72 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.17 | 0.19 | 0.04 | -0.06 | 0.00 | 0.89 | 0.01 | 0.37 | 0.16 | -0.39 | -0.39 | -0.32 | -0.29 | 0.29 | 0.86 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.13 | -0.80% | 0.96% | 7.6% |
| 2 | -0.12 | 0.17 | -0.37% | 0.64% | 5.1% |
| 5 | -0.03 | 0.21 | -0.09% | 0.49% | 3.9% |
| 10 | 0.05 | 0.26 | 0.15% | 0.41% | 3.3% |
| 20 | 0.12 | 0.31 | 0.40% | 0.36% | 2.9% |
| 40 | 0.18 | 0.35 | 0.62% | 0.33% | 2.6% |
| 60 | 0.21 | 0.37 | 0.75% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.53 | 0.54 | 0.55 | 0.54 | 0.55 | 0.54 | 0.56 | 0.55 | 0.54 | 0.54 | 0.55 | 0.56 | 0.56 | 0.56 | 0.56 | 0.58 | 0.59 | 0.60 | 0.60 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -0.19 | -0.44 | -1.28 | -1.90 | -0.19 | -0.44 |
| 2013 | 0.63 | 1.33 | 1.06 | 1.04 | 0.35 | 1.33 | 1.06 |
| 2014 | 0.31 | 0.61 | 0.34 | 0.30 | -0.26 | 0.61 | 0.34 |
| 2015 | 1.33 | 1.63 | 1.49 | 1.29 | 0.92 | 1.63 | 1.49 |
| 2016 | 0.27 | -1.37 | -1.58 | -0.50 | -1.05 | -1.37 | -1.58 |
| 2017 | 0.07 | -0.05 | -0.28 | -0.37 | -0.86 | -0.05 | -0.28 |
| 2018 | 1.01 | 1.05 | 0.87 | 1.15 | 0.74 | 1.05 | 0.87 |
| 2019 | 0.21 | -0.39 | -0.53 | -0.51 | -0.87 | -0.39 | -0.53 |
| 2020 | 1.12 | 0.71 | 0.60 | 0.27 | 0.06 | 0.71 | 0.60 |
| 2021 | 0.43 | 0.25 | 0.09 | -0.32 | -0.76 | 0.25 | 0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.37

- Top 1% of name-days: -77% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.19% against 1.31%).
- Against the market: long side 0.76% a year (Sharpe 0.40), short side 0.56% (Sharpe 0.32; positive = its names lagged the market); long share 57%. Raw: long 8.62%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.04% | 0.03 | 0.34 |
| mid | 74% | 0.97% | 0.62 | 0.35 |
| high | 23% | 0.31% | 0.22 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.046% | 3.5% | 857 |
| AVII@2004-01-02 | SRPT | 0.045% | 3.4% | 2328 |
| SHOP@2015-05-21 | SHOP | 0.038% | 2.9% | 1407 |
| TSLA@2010-06-29 | TSLA | -0.035% | -2.6% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.035% | 2.6% | 989 |
| BVSN@2004-01-02 | BVSN | -0.033% | -2.5% | 231 |
| FLGT@2016-09-29 | FLGT | 0.033% | 2.5% | 442 |
| TNDM@2013-11-14 | TNDM | 0.029% | 2.2% | 903 |
| ARIA@2004-01-02 |  | 0.029% | 2.2% | 1257 |
| BLNK@2018-02-14 | BLNK | 0.028% | 2.2% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00152 | 199.7% | 0.3027% | 2.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00070 | 281.1% | 0.1971% | 1.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00145 | 110.5% | -0.1601% | -1.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00216 | 68.6% | 0.1485% | 1.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00169 | 85.8% | -0.1446% | -1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00090 | 140.1% | 0.1255% | 1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00074 | 168.1% | 0.1239% | 0.9% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.00234 | 51.3% | 0.1198% | 0.9% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00128 | -91.8% | -0.1173% | -0.9% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00087 | 130.0% | -0.1137% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: -278% of the gross P&L (11% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.30% against 0.41%).
- Against the market: long side 0.29% a year (Sharpe 0.18), short side 0.13% (Sharpe 0.08; positive = its names lagged the market); long share 68%. Raw: long 8.15%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.00% | -0.00 | 0.34 |
| mid | 75% | 0.31% | 0.24 | 0.34 |
| high | 25% | 0.10% | 0.08 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESI@2004-01-02 | ESI | 0.034% | 8.3% | 691 |
| PTCT@2013-06-20 | PTCT | -0.033% | -8.1% | 1826 |
| PCYC@2004-01-02 |  | 0.033% | 8.0% | 857 |
| FOSL@2004-01-02 | FOSL | 0.026% | 6.3% | 2053 |
| LNG@2004-01-02 | LNG | 0.026% | 6.2% | 2517 |
| TGI@2004-01-02 | TGI | -0.025% | -6.2% | 2517 |
| AMC@2013-12-18 | AMC | 0.025% | 6.1% | 1491 |
| CUTR@2004-03-31 | CUTR | 0.025% | 6.0% | 1007 |
| PBF@2012-12-13 | PBF | -0.024% | -5.8% | 1974 |
| ARIA@2004-01-02 |  | 0.024% | 5.8% | 1257 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00103 | 199.7% | 0.2056% | 5.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00083 | 230.9% | 0.1906% | 4.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00212 | 68.6% | 0.1452% | 3.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00051 | 281.1% | 0.1439% | 3.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00083 | 171.6% | -0.1418% | -3.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00080 | 170.8% | -0.1361% | -3.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00103 | 130.0% | -0.1334% | -3.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00129 | 85.3% | 0.1100% | 2.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00097 | 110.5% | -0.1071% | -2.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00091 | 114.4% | -0.1038% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.60 | 0.62 |

## Trials

Trials in this window, every evaluation counted: **45,082**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
