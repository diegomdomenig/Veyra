# r2_nw78_same_article_laggard__h1

As main, held one row (k+1; variant e).

Family NW, catalogue idea NW78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.39 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.43 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 143% / 50% / 26% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.75 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.1758 / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.64 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 5.3% |
| cost-model cost a year | 2.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / -0.45% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 67% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.40 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.07 | 0.05 |
| residual Sharpe after momentum and reversal | 0.39 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.42 |
| rank IC x 100 | 0.23 | -0.14 |
| IC t-stat | 0.75 | -0.67 |
| P&L t-stat, gross, unsmoothed | 0.23 | 0.14 |
| Sharpe, gross, best-net half-life | 0.15 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.42 | **0.39** | -0.02 | 0.06 | 0.00 |
| unsmoothed (h0) | 0.07 | 0.03 | 0.01 | 0.10 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.01 | 0.06 | -0.08 | 0.11 | -0.01 | 0.00 | 0.01 | 0.03 | -0.08 | -0.06 | 0.01 | -0.05 | 0.00 | 0.03 | 0.03 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.92 | 0.07 | -14.57% | 14.94% | 118.6% |
| 2 | -0.64 | 0.42 | -3.47% | 5.48% | 43.5% |
| 5 | -0.49 | 0.25 | -2.03% | 2.81% | 22.3% |
| 10 | -0.44 | 0.14 | -1.51% | 1.73% | 13.7% |
| 20 | -0.36 | 0.09 | -1.08% | 1.11% | 8.8% |
| 40 | -0.26 | 0.12 | -0.71% | 0.78% | 6.2% |
| 60 | -0.20 | 0.15 | -0.53% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.19 | -0.19 | -0.19 | -0.33 | -0.30 | -0.27 | -0.39 | 0.11 | 0.00 | 0.14 | -0.21 | -0.32 | -0.02 | 0.31 | -0.18 | -0.34 | -0.04 | 0.31 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 0.37 | -0.78 | 0.81 | -1.84 | 1.09 | 0.61 |
| 2013 | -0.35 | -0.38 | -2.05 | -0.82 | -3.53 | 1.26 | 0.72 |
| 2014 | 0.79 | 0.99 | -0.16 | 1.36 | -0.24 | -0.26 | -0.80 |
| 2015 | -0.71 | -0.45 | -1.85 | -0.90 | -3.72 | -1.70 | -2.14 |
| 2016 | 0.11 | -0.65 | -2.03 | -1.41 | -3.32 | 0.30 | -0.15 |
| 2017 | 1.01 | 1.36 | 0.23 | 1.04 | -0.64 | 0.24 | -0.15 |
| 2018 | -1.42 | 1.60 | 0.63 | 0.02 | -2.00 | -0.17 | -0.52 |
| 2019 | -0.22 | -1.11 | -2.17 | -2.23 | -4.91 | -1.37 | -1.74 |
| 2020 | 0.07 | 0.32 | -0.40 | 1.04 | -0.78 | 0.70 | 0.45 |
| 2021 | 2.20 | 1.27 | 0.34 | 0.11 | -1.71 | 0.69 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.42

- Top 1% of name-days: 143% of the gross P&L (50% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 2.17% against 2.26%).
- Against the market: long side 1.33% a year (Sharpe 0.33), short side 1.02% (Sharpe 0.23; positive = its names lagged the market); long share 57%. Raw: long 9.35%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.37% | -0.18 | 0.19 |
| mid | 51% | 1.16% | 0.40 | 0.21 |
| high | 65% | 1.47% | 0.32 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BA@2004-01-02 | BA | -0.511% | -22.6% | 2493 |
| VRX@2004-01-02 | BHC | 0.459% | 20.3% | 2493 |
| TSLA@2010-06-29 | TSLA | -0.367% | -16.2% | 2493 |
| SGMS@2004-01-02 | SGMS | 0.359% | 15.9% | 2493 |
| SOLR@2008-07-24 |  | 0.355% | 15.7% | 500 |
| GME@2004-01-02 | GME | 0.308% | 13.6% | 2265 |
| ZM@2019-04-18 | ZM | -0.301% | -13.3% | 435 |
| APO@2011-03-30 | APO | 0.280% | 12.4% | 556 |
| SNAP@2017-03-02 | SNAP | -0.256% | -11.3% | 954 |
| ONCE@2015-01-30 |  | 0.250% | 11.1% | 984 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-16 | SOLR@2008-07-24 |  | -0.06462 | -55.0% | 3.5542% | 15.7% |  |
| 2020-09-01 | ZM@2019-04-18 | ZM | -0.07238 | 40.8% | -2.9519% | -13.1% |  |
| 2017-12-11 | ONCE@2015-01-30 | ONCE | -0.07505 | -35.0% | 2.6244% | 11.6% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.06725 | 37.5% | 2.5208% | 11.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.03557 | 68.6% | 2.4406% | 10.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.02536 | 92.6% | -2.3482% | -10.4% |  |
| 2018-12-26 | SGMS@2004-01-02 | SGMS | 0.18547 | 10.7% | 1.9897% | 8.8% |  |
| 2018-02-13 | TACX@2004-01-27 | HMNY | -0.05945 | -32.0% | 1.9048% | 8.4% |  |
| 2018-12-19 | VRX@2004-01-02 | BHC | -0.33285 | -5.6% | 1.8669% | 8.3% |  |
| 2014-11-18 | WFR@2004-01-02 | SUNE | 0.06075 | 29.3% | 1.7811% | 7.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: 76% of the gross P&L (47% of the absolute contributions); top 10 names: 240%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.17% against 0.54%).
- Against the market: long side 0.36% a year (Sharpe 0.07), short side -0.03% (Sharpe -0.00; positive = its names lagged the market); long share 108%. Raw: long 6.34%, short -5.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -148% | -0.80% | -0.29 | 0.16 |
| mid | 170% | 0.92% | 0.23 | 0.15 |
| high | 78% | 0.42% | 0.06 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.767% | 142.6% | 351 |
| ONCE@2015-01-30 |  | 0.704% | 130.9% | 619 |
| BA@2004-01-02 | BA | -0.635% | -118.1% | 1684 |
| TWTR@2013-11-07 | TWTR | -0.630% | -117.1% | 1192 |
| APO@2011-03-30 | APO | 0.582% | 108.2% | 397 |
| GME@2004-01-02 | GME | 0.477% | 88.7% | 1530 |
| WFR@2004-01-02 | SUNE | 0.409% | 76.2% | 486 |
| ABBVw@2012-12-10 | ABBV | -0.360% | -67.0% | 1371 |
| PAMT@2012-03-22 | HEAR | -0.340% | -63.3% | 586 |
| PINS@2019-04-18 | PINS | 0.316% | 58.9% | 315 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-16 | SOLR@2008-07-24 |  | -0.13933 | -55.0% | 7.6632% | 142.7% |  |
| 2017-12-11 | ONCE@2015-01-30 | ONCE | -0.20109 | -35.0% | 7.0320% | 131.0% |  |
| 2016-09-23 | TWTR@2013-11-07 | TWTR | -0.27782 | 21.4% | -5.9500% | -110.8% |  |
| 2014-11-18 | WFR@2004-01-02 | SUNE | 0.13014 | 29.3% | 3.8158% | 71.1% |  |
| 2020-03-24 | APO@2011-03-30 | APO | 0.21514 | 15.5% | 3.3266% | 62.0% |  |
| 2020-05-18 | CDNA@2014-07-17 | CDNA | -0.39845 | 7.8% | -3.0886% | -57.5% |  |
| 2018-12-26 | SGMS@2004-01-02 | SGMS | 0.26846 | 10.7% | 2.8801% | 53.6% |  |
| 2018-10-25 | TWTR@2013-11-07 | TWTR | 0.17374 | 15.5% | 2.6875% | 50.1% |  |
| 2016-01-22 | CWEI@2004-01-02 | CWEI | -0.17448 | 14.8% | -2.5839% | -48.1% |  |
| 2013-04-30 | NUAN@2004-01-02 | NUAN | 0.13682 | -18.3% | -2.5015% | -46.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.06 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **86,361**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
