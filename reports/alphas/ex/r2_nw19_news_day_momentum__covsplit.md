# r2_nw19_news_day_momentum__covsplit

Main where the name had 20% or more news days, reversed below (split chosen after __hi_share and __lo_share).

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -105% / 16% / -4% |
| rank IC (1 session ahead), mean | 0.0067 |
| IC information ratio, annualised | 2.06 |
| IC t-stat (Newey-West, 10 lags) | 6.81 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 6.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.77 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 0.70% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.57 | 0.58 |
| residual Sharpe after momentum and reversal | 0.43 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.64 |
| rank IC x 100 | 0.67 | 0.74 |
| IC t-stat | 6.81 | 6.42 |
| P&L t-stat, gross, unsmoothed | 1.77 | 1.84 |
| Sharpe, gross, best-net half-life | 0.51 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.30 |
| best-net half-life | 20 | 20 |
| style R² | 0.44 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.57 | **0.43** | 0.40 | -0.00 | 0.45 |
| unsmoothed (h0) | 0.57 | 0.43 | 0.40 | -0.00 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.09 | 0.01 | 0.01 | 0.01 | -0.11 | 0.62 | 0.01 | 0.26 | 0.13 | -0.24 | -0.25 | -0.14 | -0.17 | 0.19 | 0.44 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.57 | 0.01% | 1.28% | 10.1% |
| 2 | 0.19 | 0.54 | 0.51% | 0.69% | 5.5% |
| 5 | 0.21 | 0.50 | 0.56% | 0.54% | 4.2% |
| 10 | 0.19 | 0.45 | 0.51% | 0.46% | 3.6% |
| 20 | 0.27 | 0.51 | 0.72% | 0.40% | 3.2% |
| 40 | 0.22 | 0.45 | 0.59% | 0.37% | 2.9% |
| 60 | 0.19 | 0.42 | 0.51% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.67 | 0.66 | 0.65 | 0.66 | 0.64 | 0.64 | 0.64 | 0.64 | 0.64 | 0.63 | 0.64 | 0.62 | 0.63 | 0.64 | 0.64 | 0.64 | 0.63 | 0.64 | 0.63 | 0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | 1.18 | 0.34 | 1.18 | 0.34 | 1.09 | 0.74 |
| 2013 | 0.45 | 0.48 | -0.36 | 0.48 | -0.36 | 0.25 | -0.11 |
| 2014 | 0.37 | -0.45 | -1.33 | -0.45 | -1.33 | -0.82 | -1.19 |
| 2015 | 1.02 | 1.72 | 1.18 | 1.72 | 1.18 | 1.77 | 1.55 |
| 2016 | 0.38 | 0.14 | -0.45 | 0.14 | -0.45 | -0.02 | -0.29 |
| 2017 | 0.74 | 0.97 | 0.28 | 0.97 | 0.28 | 0.63 | 0.32 |
| 2018 | 1.05 | 1.27 | 0.72 | 1.27 | 0.72 | 1.46 | 1.20 |
| 2019 | 0.57 | 0.15 | -0.32 | 0.15 | -0.32 | -0.00 | -0.20 |
| 2020 | 0.73 | -0.31 | -0.70 | -0.31 | -0.70 | -0.17 | -0.36 |
| 2021 | 0.76 | 0.97 | 0.46 | 0.97 | 0.46 | 1.06 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.57

- Top 1% of name-days: -105% of the gross P&L (16% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.65% against 1.53%).
- Against the market: long side 0.51% a year (Sharpe 0.18), short side 0.97% (Sharpe 0.36; positive = its names lagged the market); long share 35%. Raw: long 8.37%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.48% | 0.45 | 0.15 |
| mid | 37% | 0.57% | 0.41 | 0.32 |
| high | 31% | 0.48% | 0.29 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.187% | -12.2% | 2285 |
| PTCT@2013-06-20 | PTCT | 0.104% | 6.8% | 1820 |
| SHOP@2015-05-21 | SHOP | 0.100% | 6.5% | 1407 |
| PLUG@2004-01-02 | PLUG | -0.091% | -6.0% | 442 |
| AMD@2004-01-02 | AMD | 0.081% | 5.3% | 1532 |
| CLVS@2011-11-16 | CLVS | 0.081% | 5.3% | 1896 |
| DXCM@2005-04-14 | DXCM | 0.080% | 5.2% | 1876 |
| BLNK@2018-02-14 | BLNK | -0.080% | -5.2% | 336 |
| NVAX@2004-01-02 | NVAX | -0.077% | -5.0% | 985 |
| NTNX@2016-09-30 | NTNX | -0.075% | -4.9% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00339 | 134.8% | -0.4570% | -3.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00228 | 199.7% | -0.4544% | -3.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00345 | 103.9% | -0.3582% | -2.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00393 | 87.3% | -0.3430% | -2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00200 | 168.1% | -0.3366% | -2.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00325 | 98.0% | -0.3188% | -2.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00319 | 95.9% | -0.3060% | -2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00210 | 145.0% | -0.3048% | -2.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00251 | 120.1% | 0.3019% | 2.0% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00403 | 74.6% | 0.3006% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.75 | 0.74 | 0.62 |

## Trials

Trials in this window, every evaluation counted: **71,143**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
