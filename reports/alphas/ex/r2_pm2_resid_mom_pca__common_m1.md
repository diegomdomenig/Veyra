# r2_pm2_resid_mom_pca__common_m1

PCA factor part over the last month (t-21..t-1) T-stat.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.39 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.45 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 16% / 23% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.00 |
| annual return, net of 5 bps | 0.96% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 1.19% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.28 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.03 | -0.12 |
| residual Sharpe after momentum and reversal | 0.39 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.33 |
| rank IC x 100 | -0.00 | 0.14 |
| IC t-stat | -0.02 | 0.58 |
| P&L t-stat, gross, unsmoothed | -0.10 | -0.37 |
| Sharpe, gross, best-net half-life | 0.48 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.39** | 0.52 | -0.08 | 0.42 |
| unsmoothed (h0) | -0.03 | 0.18 | 0.11 | -0.34 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.19 | 0.06 | 0.06 | -0.03 | 0.02 | 0.59 | 0.10 | 0.36 | 0.15 | -0.21 | -0.31 | -0.28 | -0.12 | 0.23 | 0.44 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | -0.03 | -4.22% | 3.85% | 30.5% |
| 2 | -0.63 | -0.07 | -2.28% | 1.79% | 14.2% |
| 5 | -0.45 | -0.02 | -1.61% | 1.28% | 10.2% |
| 10 | -0.26 | 0.10 | -0.92% | 1.00% | 8.0% |
| 20 | -0.04 | 0.25 | -0.14% | 0.78% | 6.2% |
| 40 | 0.16 | 0.39 | 0.56% | 0.61% | 4.8% |
| 60 | 0.26 | 0.48 | 0.96% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.05 | -0.03 | -0.04 | -0.10 | -0.05 | 0.01 | -0.03 | -0.04 | -0.01 | -0.00 | 0.02 | 0.02 | 0.05 | 0.05 | 0.04 | 0.07 | 0.07 | 0.18 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | -0.02 | -0.34 | 1.30 | -0.48 | -0.02 | -0.34 |
| 2013 | 0.52 | 1.31 | 1.05 | 0.98 | -0.87 | 1.31 | 1.05 |
| 2014 | 0.81 | 1.85 | 1.62 | 2.45 | 1.00 | 1.85 | 1.62 |
| 2015 | -0.11 | 1.12 | 0.95 | -0.45 | -1.44 | 1.12 | 0.95 |
| 2016 | -0.72 | 0.11 | -0.18 | -0.50 | -1.69 | 0.11 | -0.18 |
| 2017 | -0.14 | 0.55 | 0.28 | 0.24 | -1.17 | 0.55 | 0.28 |
| 2018 | 0.15 | -1.15 | -1.44 | 0.14 | -1.39 | -1.15 | -1.44 |
| 2019 | -0.93 | -0.63 | -0.88 | -1.73 | -3.06 | -0.63 | -0.88 |
| 2020 | -0.40 | 1.22 | 1.08 | -1.03 | -1.73 | 1.22 | 1.08 |
| 2021 | 0.08 | -0.49 | -0.70 | 0.41 | -0.37 | -0.49 | -0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: 22% of the gross P&L (16% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.63% against 1.75%).
- Against the market: long side 0.54% a year (Sharpe 0.24), short side 1.19% (Sharpe 0.61; positive = its names lagged the market); long share 31%. Raw: long 8.38%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.30% | 0.21 | 0.35 |
| mid | 31% | 0.54% | 0.34 | 0.33 |
| high | 52% | 0.91% | 0.60 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | 0.113% | 6.5% | 2014 |
| STRP@2013-08-01 |  | 0.070% | 4.0% | 565 |
| GME@2004-01-02 | GME | 0.069% | 3.9% | 2285 |
| KOSS@2004-01-02 | KOSS | 0.061% | 3.5% | 169 |
| TROX@2012-06-18 | TROX | 0.057% | 3.3% | 1658 |
| AVII@2004-01-02 | SRPT | -0.047% | -2.7% | 2328 |
| MRNA@2018-12-07 | MRNA | -0.047% | -2.7% | 525 |
| CELH@2017-05-24 | CELH | 0.046% | 2.6% | 293 |
| SDRL@2010-04-15 | SDRL | 0.044% | 2.5% | 1151 |
| ALLK@2018-07-19 | ALLK | 0.043% | 2.5% | 610 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | 0.00350 | 281.1% | 0.9848% | 5.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00425 | 199.7% | -0.8480% | -4.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00879 | 68.6% | 0.6032% | 3.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00106 | 295.4% | -0.3119% | -1.8% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00405 | 76.3% | 0.3094% | 1.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00218 | 140.1% | 0.3051% | 1.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00159 | 168.1% | 0.2672% | 1.5% |  |
| 2014-01-10 | ICPT@2004-01-02 | ICPT | 0.00366 | 61.6% | 0.2256% | 1.3% |  |
| 2021-06-03 | KOSS@2004-01-02 | KOSS | 0.00886 | -24.3% | -0.2152% | -1.2% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00432 | -48.6% | -0.2097% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: -117% of the gross P&L (14% of the absolute contributions); top 10 names: -189%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.24% against -0.12%).
- Against the market: long side -0.27% a year (Sharpe -0.12), short side 0.14% (Sharpe 0.07; positive = its names lagged the market); long share 206%. Raw: long 7.57%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | 0.01% | 0.01 | 0.34 |
| mid | -42% | 0.05% | 0.03 | 0.33 |
| high | 151% | -0.18% | -0.11 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.080% | -66.7% | 2285 |
| LXU@2004-01-02 | LXU | 0.053% | -44.0% | 1571 |
| TSLA@2010-06-29 | TSLA | 0.050% | -41.5% | 2517 |
| KOSS@2004-01-02 | KOSS | 0.043% | -35.6% | 169 |
| SNTA@2007-02-06 | MDGL | 0.041% | -33.9% | 1319 |
| MRNA@2018-12-07 | MRNA | -0.036% | 30.2% | 525 |
| AHS@2004-01-02 | AMN | -0.035% | 29.5% | 1638 |
| AERI@2013-10-25 | AERI | 0.033% | -27.4% | 1701 |
| AGS@2018-01-26 | AGS | -0.032% | 26.4% | 253 |
| BE@2018-07-25 | BE | 0.031% | -25.7% | 547 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00166 | 168.1% | 0.2783% | -23.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00364 | 68.6% | 0.2497% | -20.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00122 | 199.7% | -0.2433% | 20.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00214 | 103.9% | 0.2220% | -18.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00091 | 170.8% | 0.1552% | -12.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00109 | 134.8% | 0.1467% | -12.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00110 | 130.4% | 0.1432% | -11.9% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00166 | 84.4% | -0.1398% | 11.6% |  |
| 2020-03-18 | AGS@2018-01-26 | AGS | 0.00337 | -41.3% | -0.1394% | 11.6% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00199 | 66.2% | -0.1315% | 10.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.09 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **3,404**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
