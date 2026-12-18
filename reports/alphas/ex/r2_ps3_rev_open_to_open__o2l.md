# r2_ps3_rev_open_to_open__o2l

Minus the residual move from the open of t-1 to 15:30 of t over sigma: the PS3 window extended to the decision time.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.62 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.00 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 2.46 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 2.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.72 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -1.07 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 21.5% |
| cost-model cost a year | 7.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.79% / 1.07% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.61 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.56 | 0.14 |
| residual Sharpe after momentum and reversal | 0.62 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.64 |
| rank IC x 100 | 0.38 | 0.39 |
| IC t-stat | 2.46 | 2.05 |
| P&L t-stat, gross, unsmoothed | 1.72 | 0.50 |
| Sharpe, gross, best-net half-life | 0.69 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.05 |
| best-net half-life | 20 | 20 |
| style R² | 0.70 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.96 | **0.62** | -0.06 | 0.99 | 0.79 |
| unsmoothed (h0) | 0.56 | 0.13 | 0.06 | 0.50 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.38 | 0.06 | -0.11 | 0.08 | 0.25 | -0.35 | -0.68 | -0.09 | -0.31 | 0.18 | 0.29 | 0.18 | 0.20 | -0.04 | 0.70 | -1.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.18 | 0.56 | -10.75% | 12.40% | 98.4% |
| 2 | -0.98 | 0.93 | -3.89% | 7.36% | 58.4% |
| 5 | -0.33 | 0.96 | -1.35% | 5.07% | 40.2% |
| 10 | -0.06 | 0.90 | -0.26% | 3.72% | 29.5% |
| 20 | -0.03 | 0.69 | -0.10% | 2.71% | 21.5% |
| 40 | -0.13 | 0.40 | -0.56% | 2.00% | 15.9% |
| 60 | -0.22 | 0.23 | -0.95% | 1.70% | 13.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.01 | 0.10 | 0.01 | -0.15 | -0.02 | -0.00 | 0.02 | -0.22 | -0.18 | 0.02 | 0.11 | 0.16 | 0.05 | -0.16 | -0.03 | 0.00 | 0.04 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 2.28 | -0.42 | 1.38 | -6.06 | 2.41 | 1.26 |
| 2013 | 0.06 | 1.80 | -1.48 | 0.23 | -8.12 | 0.90 | -0.60 |
| 2014 | 0.03 | -0.35 | -2.18 | -1.11 | -6.77 | -0.76 | -1.62 |
| 2015 | 0.70 | 0.64 | -1.19 | 0.97 | -4.14 | -0.55 | -1.39 |
| 2016 | 0.70 | 1.05 | -0.85 | 1.77 | -2.93 | 1.27 | 0.24 |
| 2017 | 0.77 | 1.49 | -1.06 | 1.42 | -5.28 | 0.82 | -0.42 |
| 2018 | 0.67 | 1.45 | -0.84 | 2.34 | -3.96 | -0.08 | -1.15 |
| 2019 | -0.18 | 0.31 | -1.71 | -1.51 | -7.10 | 1.59 | 0.52 |
| 2020 | 0.52 | 1.81 | 1.25 | 0.76 | -0.91 | 1.23 | 0.90 |
| 2021 | 0.22 | 0.65 | -0.37 | 0.44 | -2.51 | 0.85 | 0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.96

- Top 1% of name-days: 67% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 4.01% against 3.96%).
- Against the market: long side 2.20% a year (Sharpe 0.96), short side 1.77% (Sharpe 0.89; positive = its names lagged the market); long share 55%. Raw: long 10.07%, short -6.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 1.40% | 0.92 | 0.33 |
| mid | 37% | 1.45% | 0.93 | 0.34 |
| high | 28% | 1.12% | 0.65 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.044% | -1.1% | 2014 |
| AMC@2013-12-18 | AMC | -0.035% | -0.9% | 1491 |
| GME@2004-01-02 | GME | -0.034% | -0.8% | 2285 |
| INSM@2004-01-02 | INSM | 0.033% | 0.8% | 2055 |
| BZH@2004-01-02 | BZH | 0.033% | 0.8% | 2307 |
| BTE@2006-03-27 | BTE | -0.029% | -0.7% | 984 |
| OSTK@2004-01-02 | OSTK | -0.028% | -0.7% | 2181 |
| GLNG@2004-01-02 | GLNG | 0.027% | 0.7% | 2517 |
| SUPN@2012-05-01 | SUPN | 0.027% | 0.7% | 1638 |
| GCO@2004-01-02 | GCO | 0.027% | 0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00146 | 281.1% | -0.4098% | -1.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00243 | 110.5% | 0.2689% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00166 | 134.8% | -0.2245% | -0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00147 | 140.1% | 0.2066% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00186 | 95.2% | -0.1773% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00120 | 145.0% | 0.1740% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00146 | 112.4% | -0.1645% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00153 | 95.1% | -0.1454% | -0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00108 | 124.5% | 0.1339% | 0.3% |  |
| 2019-12-03 | CLVS@2011-11-16 | CLVS | -0.00461 | -29.0% | 0.1336% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: -1% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.97% against 1.90%).
- Against the market: long side 0.68% a year (Sharpe 0.37), short side 1.23% (Sharpe 0.73; positive = its names lagged the market); long share 36%. Raw: long 8.56%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 1.60% | 1.18 | 0.33 |
| mid | 17% | 0.33% | 0.23 | 0.34 |
| high | -2% | -0.03% | -0.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.051% | -2.7% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.044% | -2.3% | 2012 |
| WATT@2014-03-28 | WATT | 0.033% | 1.7% | 669 |
| ASPS@2009-08-10 | ASPS | -0.032% | -1.7% | 2185 |
| ZAGG@2009-11-10 | ZAGG | 0.032% | 1.7% | 1087 |
| SGEN@2004-01-02 | SGEN | -0.031% | -1.6% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.030% | 1.6% | 1911 |
| MBI@2004-01-02 | MBI | -0.030% | -1.6% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.029% | 1.5% | 2390 |
| HNI@2004-01-02 | HNI | 0.027% | 1.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00094 | 281.1% | -0.2638% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00101 | 230.9% | -0.2341% | -1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00155 | 134.8% | -0.2089% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00081 | 193.5% | 0.1558% | 0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00089 | 168.1% | 0.1491% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00111 | 130.0% | -0.1445% | -0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00086 | 145.0% | 0.1246% | 0.7% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00225 | 53.7% | 0.1207% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00094 | 124.5% | 0.1170% | 0.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00101 | 110.5% | 0.1111% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.19 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **7,338**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
