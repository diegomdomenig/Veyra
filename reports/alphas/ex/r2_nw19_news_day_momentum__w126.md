# r2_nw19_news_day_momentum__w126

Variant d: main over rows t-126 .. t-22, 5+ news days.

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.40** |
| Sharpe, gross, unsmoothed | -0.46 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.28 / -0.38 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.50 / -0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -176% / 16% / 31% |
| rank IC (1 session ahead), mean | -0.0056 |
| IC information ratio, annualised | -1.84 |
| IC t-stat (Newey-West, 10 lags) | -6.06 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0056 / -6.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.46 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.67 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -1.74% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.77% / -0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.40 | -0.36 |
| best-gross half-life | 40 | 10 |
| Sharpe, gross, unsmoothed | -0.46 | -0.37 |
| residual Sharpe after momentum and reversal | -0.28 | -0.39 |
| Sharpe, gross, returns clipped at ±30% | -0.50 | -0.48 |
| rank IC x 100 | -0.56 | -0.62 |
| IC t-stat | -6.06 | -5.60 |
| P&L t-stat, gross, unsmoothed | -1.46 | -1.14 |
| Sharpe, gross, best-net half-life | -0.40 | -0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 | -0.62 |
| best-net half-life | 40 | 10 |
| style R² | 0.36 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.40 | **-0.28** | -0.33 | 0.03 | 0.33 |
| unsmoothed (h0) | -0.46 | -0.38 | -0.27 | 0.04 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.06 | 0.07 | -0.03 | 0.01 | 0.21 | -0.51 | -0.04 | -0.19 | -0.20 | 0.19 | 0.19 | 0.08 | 0.10 | -0.09 | 0.36 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.25 | -0.46 | -3.33% | 1.84% | 14.6% |
| 2 | -0.91 | -0.45 | -2.42% | 0.95% | 7.6% |
| 5 | -0.85 | -0.49 | -2.27% | 0.72% | 5.7% |
| 10 | -0.78 | -0.46 | -2.06% | 0.59% | 4.7% |
| 20 | -0.74 | -0.46 | -1.96% | 0.50% | 4.0% |
| 40 | -0.67 | -0.40 | -1.74% | 0.44% | 3.5% |
| 60 | -0.71 | -0.46 | -1.85% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.56 | -0.54 | -0.55 | -0.55 | -0.55 | -0.56 | -0.56 | -0.58 | -0.60 | -0.58 | -0.57 | -0.55 | -0.55 | -0.55 | -0.57 | -0.58 | -0.59 | -0.59 | -0.59 | -0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | -0.85 | -1.20 | -0.27 | -1.24 | -0.85 | -1.20 |
| 2013 | -0.36 | -0.35 | -0.70 | -0.59 | -1.65 | -0.35 | -0.70 |
| 2014 | -0.49 | 0.55 | 0.19 | -1.17 | -2.23 | 0.55 | 0.19 |
| 2015 | -0.67 | -2.45 | -2.70 | -0.97 | -1.70 | -2.45 | -2.70 |
| 2016 | -0.83 | -0.28 | -0.55 | -1.89 | -2.69 | -0.28 | -0.55 |
| 2017 | -0.43 | -0.14 | -0.49 | 0.19 | -0.75 | -0.14 | -0.49 |
| 2018 | -0.99 | -1.03 | -1.31 | -1.09 | -1.91 | -1.03 | -1.31 |
| 2019 | -0.73 | -0.08 | -0.32 | -1.01 | -1.75 | -0.08 | -0.32 |
| 2020 | -0.13 | 0.44 | 0.22 | 1.36 | 0.68 | 0.44 | 0.22 |
| 2021 | -0.71 | -0.13 | -0.33 | -0.06 | -0.64 | -0.13 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.40

- Top 1% of name-days: -176% of the gross P&L (16% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe -0.50 (return a year -1.24% against -1.05%).
- Against the market: long side -0.77% a year (Sharpe -0.29), short side -0.21% (Sharpe -0.08; positive = its names lagged the market); long share 78%. Raw: long 7.03%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | -0.65% | -0.57 | 0.20 |
| mid | 40% | -0.42% | -0.28 | 0.35 |
| high | -1% | 0.01% | 0.01 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.152% | -14.5% | 985 |
| SHOP@2015-05-21 | SHOP | -0.089% | 8.5% | 1407 |
| GME@2004-01-02 | GME | 0.085% | -8.1% | 2285 |
| DXCM@2005-04-14 | DXCM | -0.070% | 6.7% | 2333 |
| CLVS@2011-11-16 | CLVS | -0.068% | 6.5% | 1887 |
| MVIS@2004-01-02 | MVIS | -0.068% | 6.5% | 232 |
| ENPH@2012-03-30 | ENPH | -0.068% | 6.4% | 989 |
| SEDG@2015-03-26 | SEDG | -0.067% | 6.4% | 1420 |
| GPRO@2014-06-26 | GPRO | -0.065% | 6.2% | 1223 |
| ARRY@2004-01-02 |  | -0.064% | 6.1% | 983 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00327 | 199.7% | 0.6535% | -6.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00169 | 295.4% | -0.5000% | 4.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00462 | 87.3% | 0.4037% | -3.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00259 | 145.0% | 0.3757% | -3.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00117 | 281.1% | -0.3291% | 3.1% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00417 | -74.4% | -0.3104% | 3.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00302 | 95.9% | 0.2900% | -2.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00169 | 170.8% | -0.2887% | 2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00147 | 193.5% | -0.2836% | 2.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00298 | 95.2% | 0.2834% | -2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.46

- Top 1% of name-days: -119% of the gross P&L (16% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe -0.54 (return a year -1.39% against -1.24%).
- Against the market: long side -0.58% a year (Sharpe -0.21), short side -0.58% (Sharpe -0.21; positive = its names lagged the market); long share 50%. Raw: long 7.21%, short -8.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | -0.69% | -0.64 | 0.15 |
| mid | 31% | -0.38% | -0.26 | 0.32 |
| high | 14% | -0.17% | -0.10 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.125% | -10.1% | 2233 |
| NVAX@2004-01-02 | NVAX | 0.124% | -10.0% | 985 |
| PBYI@2012-10-19 | PBYI | -0.108% | 8.7% | 1708 |
| ENPH@2012-03-30 | ENPH | -0.099% | 8.0% | 940 |
| PTCT@2013-06-20 | PTCT | -0.089% | 7.2% | 1739 |
| MVIS@2004-01-02 | MVIS | -0.084% | 6.8% | 232 |
| MAXR@2017-10-10 | MAXR | 0.071% | -5.7% | 720 |
| SHOP@2015-05-21 | SHOP | -0.067% | 5.4% | 1407 |
| SEDG@2015-03-26 | SEDG | -0.067% | 5.4% | 1105 |
| DXCM@2005-04-14 | DXCM | -0.067% | 5.4% | 1751 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00269 | 295.4% | -0.7958% | 6.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00308 | 199.7% | 0.6154% | -5.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00303 | 145.0% | 0.4398% | -3.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00225 | 193.5% | -0.4350% | 3.5% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00484 | 87.3% | 0.4225% | -3.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00275 | 134.8% | 0.3714% | -3.0% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00468 | 78.6% | -0.3680% | 3.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00297 | 109.7% | 0.3258% | -2.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00115 | 281.1% | -0.3232% | 2.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00308 | 103.9% | 0.3204% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.69 | -0.55 | -0.54 |

## Trials

Trials in this window, every evaluation counted: **70,331**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
