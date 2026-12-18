# r2_nw19_news_day_momentum__vsrest

z(NMOM) - z(CAR - NMOM): news days against every other day of the window (no-news, LIST-only and earnings days).

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.51** |
| Sharpe, gross, unsmoothed | -0.64 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.39 / -0.55 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.53 / -0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -106% / 16% / 11% |
| rank IC (1 session ahead), mean | -0.0073 |
| IC information ratio, annualised | -2.07 |
| IC t-stat (Newey-West, 10 lags) | -7.10 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0073 / -7.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | -0.71 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -2.09% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.67% / -0.77% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.51 | -0.49 |
| best-gross half-life | 10 | 60 |
| Sharpe, gross, unsmoothed | -0.64 | -0.61 |
| residual Sharpe after momentum and reversal | -0.39 | -0.63 |
| Sharpe, gross, returns clipped at ±30% | -0.53 | -0.53 |
| rank IC x 100 | -0.73 | -0.82 |
| IC t-stat | -7.10 | -6.70 |
| P&L t-stat, gross, unsmoothed | -2.05 | -2.00 |
| Sharpe, gross, best-net half-life | -0.52 | -0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 | -0.66 |
| best-net half-life | 60 | 60 |
| style R² | 0.51 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.51 | **-0.39** | -0.47 | 0.03 | 0.51 |
| unsmoothed (h0) | -0.64 | -0.55 | -0.47 | 0.02 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.07 | -0.06 | -0.02 | 0.02 | 0.14 | -0.67 | -0.02 | -0.32 | -0.14 | 0.26 | 0.26 | 0.14 | 0.20 | -0.17 | 0.51 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | -0.64 | -3.36% | 1.20% | 9.6% |
| 2 | -0.89 | -0.59 | -2.66% | 0.66% | 5.2% |
| 5 | -0.82 | -0.56 | -2.43% | 0.52% | 4.1% |
| 10 | -0.75 | -0.51 | -2.23% | 0.45% | 3.6% |
| 20 | -0.81 | -0.59 | -2.39% | 0.40% | 3.2% |
| 40 | -0.77 | -0.56 | -2.23% | 0.37% | 2.9% |
| 60 | -0.73 | -0.52 | -2.09% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.73 | -0.72 | -0.70 | -0.71 | -0.69 | -0.70 | -0.70 | -0.70 | -0.70 | -0.70 | -0.70 | -0.68 | -0.69 | -0.70 | -0.69 | -0.69 | -0.68 | -0.69 | -0.69 | -0.69 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.64 | -0.74 | -1.06 | -0.89 | -1.55 | -1.05 | -1.33 |
| 2013 | -0.59 | -0.41 | -0.77 | -0.64 | -1.40 | 0.03 | -0.28 |
| 2014 | -0.46 | 0.11 | -0.23 | -0.38 | -1.10 | -0.01 | -0.30 |
| 2015 | -1.29 | -2.44 | -2.66 | -2.64 | -3.12 | -2.70 | -2.89 |
| 2016 | -0.72 | -0.87 | -1.13 | -1.24 | -1.75 | -0.40 | -0.63 |
| 2017 | -0.78 | -0.35 | -0.64 | -0.80 | -1.39 | -0.59 | -0.85 |
| 2018 | -1.12 | -1.03 | -1.29 | -1.05 | -1.57 | -0.76 | -1.00 |
| 2019 | -0.46 | 0.09 | -0.12 | -0.22 | -0.65 | 0.16 | -0.02 |
| 2020 | -0.46 | 0.67 | 0.49 | 0.91 | 0.56 | 0.17 | 0.01 |
| 2021 | -0.82 | -0.73 | -0.91 | -0.53 | -0.91 | -0.52 | -0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.51

- Top 1% of name-days: -106% of the gross P&L (16% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe -0.53 (return a year -1.52% against -1.53%).
- Against the market: long side -0.81% a year (Sharpe -0.29), short side -0.65% (Sharpe -0.22; positive = its names lagged the market); long share 55%. Raw: long 6.99%, short -8.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | -0.39% | -0.37 | 0.15 |
| mid | 45% | -0.68% | -0.44 | 0.33 |
| high | 30% | -0.46% | -0.26 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.139% | 9.1% | 1821 |
| NVAX@2004-01-02 | NVAX | 0.135% | -8.8% | 985 |
| MRNA@2018-12-07 | MRNA | 0.115% | -7.5% | 525 |
| MNK@2013-07-01 | MNK | 0.107% | -7.0% | 1302 |
| CLVS@2011-11-16 | CLVS | -0.101% | 6.6% | 1904 |
| SHOP@2015-05-21 | SHOP | -0.094% | 6.1% | 1407 |
| DXCM@2005-04-14 | DXCM | -0.093% | 6.1% | 1937 |
| ENPH@2012-03-30 | ENPH | -0.092% | 6.0% | 989 |
| WFR@2004-01-02 | SUNE | -0.076% | 5.0% | 671 |
| VRX@2004-01-02 | BHC | 0.075% | -4.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00251 | 295.4% | -0.7428% | 4.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00250 | 199.7% | 0.4994% | -3.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00196 | 193.5% | -0.3802% | 2.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00426 | 87.7% | 0.3739% | -2.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00260 | 140.1% | -0.3646% | 2.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00515 | 68.6% | -0.3533% | 2.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00291 | 109.7% | -0.3193% | 2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00133 | 230.9% | 0.3082% | -2.0% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00394 | 73.9% | -0.2909% | 1.9% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00414 | 69.6% | -0.2883% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.64

- Top 1% of name-days: -69% of the gross P&L (16% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe -0.64 (return a year -1.86% against -1.90%).
- Against the market: long side -1.11% a year (Sharpe -0.40), short side -0.71% (Sharpe -0.24; positive = its names lagged the market); long share 61%. Raw: long 6.68%, short -8.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | -0.44% | -0.42 | 0.15 |
| mid | 49% | -0.94% | -0.60 | 0.32 |
| high | 27% | -0.52% | -0.30 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.147% | -7.7% | 985 |
| PBYI@2012-10-19 | PBYI | -0.131% | 6.9% | 1821 |
| MRNA@2018-12-07 | MRNA | 0.112% | -5.9% | 525 |
| MNK@2013-07-01 | MNK | 0.105% | -5.5% | 1302 |
| PTCT@2013-06-20 | PTCT | -0.098% | 5.2% | 1820 |
| ENPH@2012-03-30 | ENPH | -0.096% | 5.1% | 989 |
| CLVS@2011-11-16 | CLVS | -0.095% | 5.0% | 1896 |
| SHOP@2015-05-21 | SHOP | -0.094% | 4.9% | 1407 |
| DXCM@2005-04-14 | DXCM | -0.091% | 4.8% | 1876 |
| FSLR@2006-11-17 | FSLR | 0.086% | -4.5% | 2420 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00259 | 295.4% | -0.7656% | 4.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00253 | 199.7% | 0.5058% | -2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00210 | 193.5% | -0.4064% | 2.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00575 | 68.6% | -0.3947% | 2.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00280 | 140.1% | -0.3929% | 2.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00426 | 87.7% | 0.3739% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00136 | 230.9% | 0.3136% | -1.7% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00421 | 73.9% | -0.3109% | 1.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00315 | 98.0% | 0.3088% | -1.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00280 | 109.7% | -0.3071% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.57 | -0.80 | -0.75 |

## Trials

Trials in this window, every evaluation counted: **70,646**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
