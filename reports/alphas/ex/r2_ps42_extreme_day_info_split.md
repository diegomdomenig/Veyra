# r2_ps42_extreme_day_info_split

Close panel (d = t-1): on days with |z| > 3, sign(z) min(|z|, 8)/3 (2 info - 1) with info = 0.5 x overnight share of the move + 0.5 clip(av/2, 0, 1) (daily-bar dollar volume against its 63-session median), carried 5 sessions with linear decay: catalogue main.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.01 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.47 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 0% / 15% / -5% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 0.94 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.00 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.00% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.13% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.55 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.07 | -0.14 |
| residual Sharpe after momentum and reversal | -0.01 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.59 |
| rank IC x 100 | 0.06 | 0.08 |
| IC t-stat | 0.94 | 0.98 |
| P&L t-stat, gross, unsmoothed | -0.20 | -0.40 |
| Sharpe, gross, best-net half-life | 0.40 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **-0.01** | 0.09 | 0.23 | 0.22 |
| unsmoothed (h0) | -0.07 | -0.37 | 0.11 | 0.52 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.13 | 0.05 | -0.09 | 0.05 | 0.18 | 0.21 | -0.43 | 0.12 | 0.03 | -0.04 | 0.05 | 0.12 | 0.05 | 0.10 | 0.30 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.57 | -0.07 | -9.49% | 8.83% | 70.1% |
| 2 | -1.22 | -0.11 | -5.12% | 4.39% | 34.9% |
| 5 | -0.93 | -0.04 | -2.89% | 2.51% | 19.9% |
| 10 | -0.64 | 0.07 | -1.58% | 1.51% | 12.0% |
| 20 | -0.28 | 0.26 | -0.61% | 0.94% | 7.4% |
| 40 | -0.07 | 0.37 | -0.13% | 0.64% | 5.1% |
| 60 | -0.00 | 0.40 | -0.00% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.06 | 0.05 | 0.10 | 0.16 | 0.09 | 0.12 | 0.10 | 0.03 | 0.08 | 0.06 | 0.01 | 0.01 | 0.05 | 0.01 | -0.05 | -0.04 | -0.02 | -0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | 0.77 | 0.12 | -1.41 | -3.67 | 0.77 | 0.12 |
| 2013 | -0.02 | -0.79 | -1.50 | 0.77 | -1.88 | -0.79 | -1.50 |
| 2014 | -0.03 | -1.08 | -1.60 | -0.22 | -2.15 | -1.08 | -1.60 |
| 2015 | 0.19 | 0.71 | 0.16 | -0.53 | -2.60 | 0.71 | 0.16 |
| 2016 | 0.01 | 0.25 | -0.35 | 0.61 | -0.82 | 0.25 | -0.35 |
| 2017 | -0.02 | 1.63 | 1.09 | -0.68 | -2.39 | 1.63 | 1.09 |
| 2018 | 0.01 | 0.69 | 0.09 | -0.67 | -2.61 | 0.69 | 0.09 |
| 2019 | 0.08 | -0.17 | -0.71 | -0.48 | -2.03 | -0.17 | -0.71 |
| 2020 | 0.47 | 0.59 | 0.40 | 1.50 | 0.60 | 0.59 | 0.40 |
| 2021 | 0.27 | 1.29 | 0.86 | -0.78 | -1.86 | 1.29 | 0.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: 0% of the gross P&L (15% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.90% against 0.80%).
- Against the market: long side 0.69% a year (Sharpe 0.54), short side 0.13% (Sharpe 0.11; positive = its names lagged the market); long share 84%. Raw: long 8.54%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.11% | -0.11 | 0.34 |
| mid | 85% | 0.68% | 0.67 | 0.34 |
| high | 28% | 0.23% | 0.28 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.087% | -10.9% | 2325 |
| BNFT@2013-09-18 | BNFT | 0.044% | 5.5% | 1423 |
| HIBB@2004-01-02 | HIBB | 0.041% | 5.1% | 2517 |
| GME@2004-01-02 | GME | -0.040% | -5.0% | 2235 |
| IPOC@2020-06-12 | CLOV | -0.040% | -5.0% | 123 |
| GTIV@2004-01-02 |  | 0.038% | 4.8% | 583 |
| EAGL@2015-11-05 | WSC | -0.038% | -4.7% | 789 |
| HUBS@2014-10-09 | HUBS | 0.038% | 4.7% | 1495 |
| EXPI@2018-05-21 | EXPI | 0.035% | 4.4% | 287 |
| TROX@2012-06-18 | TROX | -0.035% | -4.3% | 1539 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00238 | 134.8% | -0.3204% | -4.0% |  |
| 2021-08-09 | MOXC@2016-11-15 | MOXC | 0.01367 | -20.8% | -0.2843% | -3.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00148 | 170.8% | -0.2526% | -3.2% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00284 | 78.6% | -0.2235% | -2.8% |  |
| 2021-08-12 | MOXC@2016-11-15 | MOXC | 0.01682 | -12.9% | -0.2174% | -2.7% |  |
| 2021-08-10 | MOXC@2016-11-15 | MOXC | 0.01595 | 13.6% | 0.2162% | 2.7% |  |
| 2021-02-05 | GPRO@2014-06-26 | GPRO | -0.01115 | -19.1% | 0.2134% | 2.7% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | 0.00705 | -30.0% | -0.2114% | -2.7% |  |
| 2012-10-12 | AVII@2004-01-02 | SRPT | 0.01704 | -11.8% | -0.2007% | -2.5% |  |
| 2014-02-07 | RXII@2008-03-12 | GALE | -0.01238 | 15.5% | -0.1914% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: 190% of the gross P&L (17% of the absolute contributions); top 10 names: 405%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.26% against -0.41%).
- Against the market: long side -1.06% a year (Sharpe -0.24), short side 0.63% (Sharpe 0.13; positive = its names lagged the market); long share 249%. Raw: long 6.58%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | 0.03% | 0.01 | 0.34 |
| mid | 151% | -0.62% | -0.17 | 0.33 |
| high | -44% | 0.18% | 0.06 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.600% | 147.0% | 151 |
| NVAX@2004-01-02 | NVAX | 0.320% | -78.4% | 92 |
| PBYI@2012-10-19 | PBYI | -0.308% | 75.4% | 186 |
| PRVB@2018-07-24 | PRVB | -0.280% | 68.7% | 40 |
| ARCT@2017-11-16 | ARCT | -0.279% | 68.3% | 35 |
| KRYS@2017-09-20 | KRYS | 0.207% | -50.8% | 29 |
| MMR@2004-01-02 | MMR | -0.195% | 47.8% | 45 |
| MYOV@2016-10-27 | MYOV | -0.192% | 47.0% | 25 |
| MBI@2004-01-02 | MBI | -0.165% | 40.4% | 252 |
| OMER@2009-10-08 | OMER | -0.161% | 39.4% | 153 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.02293 | 134.8% | -3.0913% | 75.8% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.08199 | -28.7% | -2.3567% | 57.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.02137 | 92.7% | -1.9813% | 48.6% |  |
| 2021-01-07 | ARCT@2017-11-16 | ARCT | -0.05544 | 35.6% | -1.9764% | 48.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.02000 | -84.5% | 1.6908% | -41.4% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01368 | 121.7% | 1.6642% | -40.8% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.04160 | -38.4% | -1.5972% | 39.2% |  |
| 2019-12-05 | CLVS@2011-11-16 | CLVS | -0.05934 | -26.9% | 1.5962% | -39.1% |  |
| 2021-01-04 | ARCT@2017-11-16 | ARCT | -0.12238 | 12.7% | -1.5572% | 38.2% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.02366 | 65.4% | -1.5476% | 37.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.06 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **36,220**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
