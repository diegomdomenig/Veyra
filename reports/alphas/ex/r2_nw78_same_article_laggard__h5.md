# r2_nw78_same_article_laggard__h5

As main, decayed over rows k+1 .. k+5 (variant e).

Family NW, catalogue idea NW78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.26 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.30 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 117% / 50% / 80% |
| rank IC (1 session ahead), mean | -0.0026 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.35 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0129 / 0.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.90 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -1.17% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / -0.72% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.31 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.29 | 0.31 |
| residual Sharpe after momentum and reversal | 0.26 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.33 |
| rank IC x 100 | -0.26 | 0.15 |
| IC t-stat | -1.35 | 0.90 |
| P&L t-stat, gross, unsmoothed | 0.89 | 0.97 |
| Sharpe, gross, best-net half-life | -0.13 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.29 | **0.26** | -0.04 | 0.08 | 0.00 |
| unsmoothed (h0) | 0.29 | 0.26 | -0.04 | 0.08 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.01 | 0.05 | -0.09 | 0.12 | -0.00 | -0.01 | 0.01 | 0.02 | -0.05 | -0.05 | 0.00 | -0.03 | -0.01 | 0.02 | 0.02 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | 0.29 | -5.47% | 7.00% | 55.5% |
| 2 | -0.70 | 0.14 | -3.48% | 3.93% | 31.2% |
| 5 | -0.68 | -0.02 | -2.82% | 2.49% | 19.8% |
| 10 | -0.65 | -0.12 | -2.29% | 1.63% | 12.9% |
| 20 | -0.61 | -0.17 | -1.81% | 1.05% | 8.3% |
| 40 | -0.53 | -0.16 | -1.39% | 0.71% | 5.6% |
| 60 | -0.47 | -0.13 | -1.17% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.26 | -0.15 | -0.19 | -0.46 | -0.49 | -0.23 | -0.19 | -0.06 | 0.06 | -0.06 | 0.06 | -0.06 | -0.15 | -0.17 | -0.01 | -0.09 | -0.07 | 0.10 | 0.04 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.14 | -1.30 | 0.14 | -1.30 | 0.68 | 0.26 |
| 2013 | -0.86 | -0.55 | -2.43 | -0.55 | -2.43 | 1.07 | 0.57 |
| 2014 | -0.79 | 0.59 | -0.78 | 0.59 | -0.78 | -0.54 | -1.04 |
| 2015 | -0.28 | -0.55 | -2.09 | -0.55 | -2.09 | -1.42 | -1.85 |
| 2016 | -0.42 | -1.07 | -2.24 | -1.07 | -2.24 | 0.51 | 0.13 |
| 2017 | 0.47 | 0.70 | -0.59 | 0.70 | -0.59 | -0.14 | -0.51 |
| 2018 | -0.38 | 1.38 | 0.15 | 1.38 | 0.15 | -0.28 | -0.62 |
| 2019 | -0.03 | -1.20 | -2.39 | -1.20 | -2.39 | -1.37 | -1.71 |
| 2020 | -0.57 | 1.03 | 0.28 | 1.03 | 0.28 | 0.21 | -0.03 |
| 2021 | 0.02 | 1.56 | 0.53 | 1.56 | 0.53 | -0.10 | -0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.29

- Top 1% of name-days: 117% of the gross P&L (50% of the absolute contributions); top 10 names: 80%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 1.71% against 1.77%).
- Against the market: long side 1.33% a year (Sharpe 0.29), short side 0.61% (Sharpe 0.12; positive = its names lagged the market); long share 68%. Raw: long 9.26%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -41% | -0.72% | -0.30 | 0.21 |
| mid | 68% | 1.21% | 0.37 | 0.22 |
| high | 73% | 1.29% | 0.25 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWTR@2013-11-07 | TWTR | -0.533% | -30.1% | 1787 |
| GME@2004-01-02 | GME | 0.455% | 25.6% | 2267 |
| VRX@2004-01-02 | BHC | 0.448% | 25.3% | 2493 |
| AMZN@2004-01-02 | AMZN | 0.431% | 24.3% | 2493 |
| ONCE@2015-01-30 |  | 0.359% | 20.2% | 984 |
| BA@2004-01-02 | BA | -0.355% | -20.0% | 2493 |
| SGMS@2004-01-02 | SGMS | 0.315% | 17.8% | 2493 |
| KSS@2004-01-02 | KSS | 0.299% | 16.9% | 2493 |
| MYL@2004-01-02 |  | -0.273% | -15.4% | 2221 |
| DALw@2007-04-26 | DAL | 0.272% | 15.3% | 2493 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-23 | TWTR@2013-11-07 | TWTR | -0.17639 | 21.4% | -3.7778% | -21.3% |  |
| 2020-09-01 | ZM@2019-04-18 | ZM | -0.08941 | 40.8% | -3.6465% | -20.6% |  |
| 2017-12-11 | ONCE@2015-01-30 | ONCE | -0.09354 | -35.0% | 3.2709% | 18.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.04487 | 68.6% | 3.0788% | 17.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.03135 | 92.6% | -2.9036% | -16.4% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.04849 | -55.0% | 2.6667% | 15.1% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.06447 | 37.5% | 2.4165% | 13.7% |  |
| 2021-01-26 | VTIQ@2018-06-11 | NKLA | 0.08551 | 23.6% | 2.0201% | 11.4% |  |
| 2020-04-17 | SSP@2004-01-02 | SSP | -0.08340 | 24.0% | -2.0021% | -11.3% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | 0.05516 | 35.8% | 1.9750% | 11.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.12 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **86,417**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
