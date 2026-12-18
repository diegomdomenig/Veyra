# r2_nw19_news_day_momentum__flip_vsrest

__vsrest reversed: z(CAR - NMOM) - z(NMOM), every other day against news days.

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -69% / 16% / 8% |
| rank IC (1 session ahead), mean | 0.0073 |
| IC information ratio, annualised | 2.07 |
| IC t-stat (Newey-West, 10 lags) | 7.10 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0073 / 7.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.05 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 1.09% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.89% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.61 |
| residual Sharpe after momentum and reversal | 0.55 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.63 |
| rank IC x 100 | 0.73 | 0.82 |
| IC t-stat | 7.10 | 6.70 |
| P&L t-stat, gross, unsmoothed | 2.05 | 2.00 |
| Sharpe, gross, best-net half-life | 0.59 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.37 |
| best-net half-life | 20 | 20 |
| style R² | 0.53 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.64 | **0.55** | 0.47 | -0.02 | 0.51 |
| unsmoothed (h0) | 0.64 | 0.55 | 0.47 | -0.02 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.04 | 0.05 | 0.01 | -0.02 | -0.15 | 0.68 | 0.01 | 0.26 | 0.18 | -0.23 | -0.23 | -0.14 | -0.17 | 0.15 | 0.53 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.64 | 0.45% | 1.20% | 9.6% |
| 2 | 0.28 | 0.59 | 0.84% | 0.66% | 5.2% |
| 5 | 0.30 | 0.56 | 0.89% | 0.52% | 4.1% |
| 10 | 0.28 | 0.51 | 0.83% | 0.45% | 3.6% |
| 20 | 0.37 | 0.59 | 1.09% | 0.40% | 3.2% |
| 40 | 0.34 | 0.56 | 1.00% | 0.37% | 2.9% |
| 60 | 0.31 | 0.52 | 0.89% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.73 | 0.72 | 0.70 | 0.71 | 0.69 | 0.70 | 0.70 | 0.70 | 0.70 | 0.70 | 0.70 | 0.68 | 0.69 | 0.70 | 0.69 | 0.69 | 0.68 | 0.69 | 0.69 | 0.69 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 0.89 | 0.23 | 0.89 | 0.23 | 1.04 | 0.74 |
| 2013 | 0.59 | 0.64 | -0.11 | 0.64 | -0.11 | 0.34 | 0.01 |
| 2014 | 0.46 | 0.38 | -0.33 | 0.38 | -0.33 | -0.02 | -0.34 |
| 2015 | 1.29 | 2.64 | 2.16 | 2.64 | 2.16 | 2.50 | 2.30 |
| 2016 | 0.72 | 1.24 | 0.73 | 1.24 | 0.73 | 0.90 | 0.66 |
| 2017 | 0.78 | 0.80 | 0.21 | 0.80 | 0.21 | 0.52 | 0.25 |
| 2018 | 1.12 | 1.05 | 0.54 | 1.05 | 0.54 | 1.08 | 0.83 |
| 2019 | 0.46 | 0.22 | -0.20 | 0.22 | -0.20 | 0.03 | -0.16 |
| 2020 | 0.46 | -0.91 | -1.27 | -0.91 | -1.27 | -0.57 | -0.75 |
| 2021 | 0.82 | 0.53 | 0.15 | 0.53 | 0.15 | 0.68 | 0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.64

- Top 1% of name-days: -69% of the gross P&L (16% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.86% against 1.90%).
- Against the market: long side 0.71% a year (Sharpe 0.24), short side 1.11% (Sharpe 0.40; positive = its names lagged the market); long share 39%. Raw: long 8.58%, short -6.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.44% | 0.42 | 0.15 |
| mid | 49% | 0.94% | 0.60 | 0.32 |
| high | 27% | 0.52% | 0.30 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.147% | -7.7% | 985 |
| PBYI@2012-10-19 | PBYI | 0.131% | 6.9% | 1821 |
| MRNA@2018-12-07 | MRNA | -0.112% | -5.9% | 525 |
| MNK@2013-07-01 | MNK | -0.105% | -5.5% | 1302 |
| PTCT@2013-06-20 | PTCT | 0.098% | 5.2% | 1820 |
| ENPH@2012-03-30 | ENPH | 0.096% | 5.1% | 989 |
| CLVS@2011-11-16 | CLVS | 0.095% | 5.0% | 1896 |
| SHOP@2015-05-21 | SHOP | 0.094% | 4.9% | 1407 |
| DXCM@2005-04-14 | DXCM | 0.091% | 4.8% | 1876 |
| FSLR@2006-11-17 | FSLR | -0.086% | -4.5% | 2420 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00259 | 295.4% | 0.7656% | 4.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00253 | 199.7% | -0.5058% | -2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00210 | 193.5% | 0.4064% | 2.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00575 | 68.6% | 0.3947% | 2.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00280 | 140.1% | 0.3929% | 2.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00426 | 87.7% | -0.3739% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00136 | 230.9% | -0.3136% | -1.7% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00421 | 73.9% | 0.3109% | 1.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00315 | 98.0% | -0.3088% | -1.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00280 | 109.7% | 0.3071% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.80 | 0.75 |

## Trials

Trials in this window, every evaluation counted: **70,996**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
