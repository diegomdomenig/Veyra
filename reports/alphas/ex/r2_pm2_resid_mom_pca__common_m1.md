# r2_pm2_resid_mom_pca__common_m1

PCA factor part over the last month (t-21..t-1) T-stat.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.47** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.39 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.44 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 16% / 29% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.00 |
| IC t-stat (Newey-West, 10 lags) | -0.01 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.94% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 1.10% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.28 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.06 | -0.12 |
| residual Sharpe after momentum and reversal | 0.39 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.32 |
| rank IC x 100 | -0.00 | 0.14 |
| IC t-stat | -0.01 | 0.60 |
| P&L t-stat, gross, unsmoothed | -0.18 | -0.39 |
| Sharpe, gross, best-net half-life | 0.47 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.47 | **0.39** | 0.52 | -0.08 | 0.42 |
| unsmoothed (h0) | -0.06 | 0.17 | 0.12 | -0.34 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.19 | 0.07 | 0.07 | -0.03 | -0.00 | 0.58 | 0.09 | 0.35 | 0.16 | -0.30 | -0.32 | -0.28 | -0.25 | 0.21 | 0.44 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | -0.06 | -4.32% | 3.86% | 30.6% |
| 2 | -0.65 | -0.09 | -2.35% | 1.79% | 14.2% |
| 5 | -0.47 | -0.04 | -1.69% | 1.28% | 10.2% |
| 10 | -0.28 | 0.07 | -0.99% | 1.00% | 7.9% |
| 20 | -0.06 | 0.23 | -0.20% | 0.78% | 6.2% |
| 40 | 0.15 | 0.39 | 0.54% | 0.61% | 4.8% |
| 60 | 0.26 | 0.47 | 0.94% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.04 | -0.03 | -0.04 | -0.11 | -0.06 | 0.02 | -0.01 | -0.02 | 0.01 | 0.01 | 0.04 | 0.04 | 0.06 | 0.05 | 0.04 | 0.07 | 0.07 | 0.19 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | 0.24 | -0.08 | 1.39 | -0.35 | 0.24 | -0.08 |
| 2013 | 0.48 | 1.26 | 1.01 | 0.92 | -0.93 | 1.26 | 1.01 |
| 2014 | 0.78 | 2.01 | 1.76 | 2.34 | 0.89 | 2.01 | 1.76 |
| 2015 | -0.07 | 1.17 | 1.01 | -0.49 | -1.47 | 1.17 | 1.01 |
| 2016 | -0.66 | 0.12 | -0.16 | -0.47 | -1.66 | 0.12 | -0.16 |
| 2017 | -0.12 | 0.66 | 0.39 | 0.26 | -1.13 | 0.66 | 0.39 |
| 2018 | 0.08 | -1.18 | -1.46 | 0.08 | -1.47 | -1.18 | -1.46 |
| 2019 | -0.92 | -0.84 | -1.10 | -1.68 | -3.00 | -0.84 | -1.10 |
| 2020 | -0.43 | 1.17 | 1.03 | -1.15 | -1.85 | 1.17 | 1.03 |
| 2021 | 0.14 | -0.64 | -0.85 | 0.42 | -0.35 | -0.64 | -0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.47

- Top 1% of name-days: 21% of the gross P&L (16% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.60% against 1.73%).
- Against the market: long side 0.62% a year (Sharpe 0.27), short side 1.10% (Sharpe 0.56; positive = its names lagged the market); long share 36%. Raw: long 8.49%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.34% | 0.24 | 0.34 |
| mid | 27% | 0.47% | 0.29 | 0.33 |
| high | 53% | 0.93% | 0.61 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.104% | 6.0% | 2014 |
| GME@2004-01-02 | GME | 0.070% | 4.1% | 2285 |
| STRP@2013-08-01 |  | 0.069% | 4.0% | 565 |
| KOSS@2004-01-02 | KOSS | 0.065% | 3.8% | 169 |
| TROX@2012-06-18 | TROX | 0.058% | 3.3% | 1658 |
| ALLK@2018-07-19 | ALLK | 0.048% | 2.8% | 610 |
| CELH@2017-05-24 | CELH | 0.047% | 2.7% | 293 |
| MRNA@2018-12-07 | MRNA | -0.046% | -2.7% | 525 |
| RUBI@2014-04-02 | MGNI | 0.046% | 2.7% | 944 |
| NVAX@2004-01-02 | NVAX | 0.045% | 2.6% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00323 | 281.1% | 0.9082% | 5.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00386 | 199.7% | -0.7714% | -4.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00952 | 68.6% | 0.6532% | 3.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00118 | 295.4% | -0.3496% | -2.0% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00450 | 76.3% | 0.3434% | 2.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00244 | 110.5% | 0.2694% | 1.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00186 | 140.1% | 0.2605% | 1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00144 | 168.1% | 0.2425% | 1.4% |  |
| 2021-06-03 | KOSS@2004-01-02 | KOSS | 0.00956 | -24.3% | -0.2322% | -1.3% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00448 | -48.6% | -0.2174% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: -16% of the gross P&L (14% of the absolute contributions); top 10 names: -111%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.33% against -0.21%).
- Against the market: long side -0.28% a year (Sharpe -0.12), short side 0.05% (Sharpe 0.03; positive = its names lagged the market); long share 124%. Raw: long 7.59%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | 0.06% | 0.04 | 0.33 |
| mid | -3% | 0.01% | 0.00 | 0.34 |
| high | 131% | -0.28% | -0.17 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.087% | -41.2% | 2285 |
| LXU@2004-01-02 | LXU | 0.051% | -24.2% | 1592 |
| TSLA@2010-06-29 | TSLA | 0.049% | -23.3% | 2517 |
| KOSS@2004-01-02 | KOSS | 0.044% | -21.0% | 169 |
| SNTA@2007-02-06 | MDGL | 0.042% | -19.9% | 1319 |
| MRNA@2018-12-07 | MRNA | -0.035% | 16.8% | 525 |
| AHS@2004-01-02 | AMN | -0.034% | 16.1% | 1638 |
| AGS@2018-01-26 | AGS | -0.032% | 15.2% | 253 |
| TASR@2004-01-02 | AXON | 0.032% | -15.1% | 2266 |
| AERI@2013-10-25 | AERI | 0.031% | -14.9% | 1723 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00156 | 168.1% | 0.2618% | -12.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00375 | 68.6% | 0.2576% | -12.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00113 | 199.7% | -0.2254% | 10.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00204 | 103.9% | 0.2116% | -10.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00098 | 170.8% | 0.1674% | -7.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00123 | 134.8% | 0.1663% | -7.9% |  |
| 2020-03-18 | AGS@2018-01-26 | AGS | 0.00352 | -41.3% | -0.1454% | 6.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00107 | 130.4% | 0.1400% | -6.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00164 | 84.4% | -0.1384% | 6.5% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00205 | 66.2% | -0.1359% | 6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.07 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **9,438**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
