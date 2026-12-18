# r2_lc11_ctrl_rev1_nonews

Control: minus the residual move of t-1 for stocks named in no article (1-5 tickers) known on t-1 or t-2, |z| in [0.5, 5]; 0 elsewhere [D].

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.63 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.99 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 14% / -2% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.33 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 59% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.36 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.93 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -1.49 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 18.8% |
| cost-model cost a year | 7.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / 0.77% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.71 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.48 | 0.19 |
| residual Sharpe after momentum and reversal | 0.63 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.74 |
| rank IC x 100 | 0.03 | -0.01 |
| IC t-stat | 0.33 | -0.05 |
| P&L t-stat, gross, unsmoothed | 1.36 | 0.61 |
| Sharpe, gross, best-net half-life | 0.50 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.07 |
| best-net half-life | 40 | 40 |
| style R² | 0.66 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.95 | **0.63** | -0.06 | 0.82 | 0.80 |
| unsmoothed (h0) | 0.48 | -0.04 | 0.03 | 0.46 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.32 | -0.02 | -0.10 | 0.08 | 0.19 | -0.54 | -0.49 | -0.20 | -0.31 | 0.27 | 0.34 | 0.26 | 0.25 | -0.11 | 0.66 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.39 | 0.48 | -17.62% | 18.69% | 148.3% |
| 2 | -2.04 | 0.91 | -6.74% | 9.50% | 75.4% |
| 5 | -0.93 | 0.95 | -3.18% | 6.20% | 49.2% |
| 10 | -0.43 | 0.93 | -1.50% | 4.45% | 35.3% |
| 20 | -0.24 | 0.75 | -0.83% | 3.21% | 25.5% |
| 40 | -0.21 | 0.50 | -0.77% | 2.37% | 18.8% |
| 60 | -0.25 | 0.36 | -0.93% | 2.03% | 16.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.00 | 0.22 | -0.14 | -0.10 | 0.08 | 0.04 | 0.06 | -0.17 | -0.04 | 0.08 | 0.07 | 0.13 | -0.04 | -0.11 | 0.00 | 0.08 | 0.07 | -0.02 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 2.04 | -1.66 | 2.85 | -8.34 | 2.30 | 1.17 |
| 2013 | 0.12 | 1.60 | -2.82 | 1.31 | -12.42 | 0.26 | -1.04 |
| 2014 | -0.36 | -0.06 | -2.54 | -1.48 | -11.32 | -0.40 | -1.24 |
| 2015 | 0.17 | 0.95 | -1.50 | 0.86 | -7.92 | -0.81 | -1.49 |
| 2016 | 0.00 | 0.37 | -2.43 | 0.52 | -8.11 | 1.18 | 0.15 |
| 2017 | -0.08 | 1.01 | -2.35 | 0.05 | -10.94 | 0.69 | -0.33 |
| 2018 | 0.27 | 1.19 | -1.89 | 1.93 | -7.81 | -0.39 | -1.29 |
| 2019 | -0.63 | 0.52 | -2.27 | -1.71 | -10.73 | 1.30 | 0.44 |
| 2020 | 0.30 | 1.78 | 0.96 | 1.08 | -2.17 | 0.73 | 0.38 |
| 2021 | -0.02 | 0.93 | -0.70 | -0.03 | -5.24 | 1.03 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.95

- Top 1% of name-days: 61% of the gross P&L (14% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 3.31% against 3.27%).
- Against the market: long side 1.77% a year (Sharpe 0.93), short side 1.50% (Sharpe 0.89; positive = its names lagged the market); long share 54%. Raw: long 9.64%, short -6.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.78% | 0.50 | 0.36 |
| mid | 43% | 1.41% | 0.99 | 0.34 |
| high | 33% | 1.08% | 0.95 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.050% | -1.5% | 2014 |
| INSM@2004-01-02 | INSM | 0.044% | 1.3% | 2055 |
| UNFI@2004-01-02 | UNFI | -0.034% | -1.1% | 2517 |
| BTE@2006-03-27 | BTE | -0.033% | -1.0% | 984 |
| PBYI@2012-10-19 | PBYI | 0.033% | 1.0% | 1951 |
| HOLI@2008-08-01 | HOLI | 0.032% | 1.0% | 2390 |
| MXWL@2004-01-02 | MXWL | -0.032% | -1.0% | 901 |
| OSTK@2004-01-02 | OSTK | -0.031% | -1.0% | 2181 |
| CHRS@2014-11-06 | CHRS | 0.031% | 0.9% | 1491 |
| SSYS@2004-01-02 | SSYS | -0.030% | -0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00157 | 281.1% | -0.4426% | -1.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00252 | 110.5% | 0.2786% | 0.9% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00268 | -75.9% | 0.2033% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00118 | 171.6% | 0.2027% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00166 | 119.6% | 0.1980% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00195 | 95.1% | -0.1852% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00135 | 130.4% | 0.1755% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00124 | 140.1% | 0.1743% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00120 | 145.0% | 0.1734% | 0.5% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00300 | -54.0% | -0.1618% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 38% of the gross P&L (15% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.38% against 1.32%).
- Against the market: long side 0.50% a year (Sharpe 0.32), short side 0.82% (Sharpe 0.56; positive = its names lagged the market); long share 38%. Raw: long 8.37%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.39% | 0.27 | 0.36 |
| mid | 47% | 0.62% | 0.46 | 0.34 |
| high | 24% | 0.32% | 0.33 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZAGG@2009-11-10 | ZAGG | 0.045% | 3.4% | 1087 |
| ICPT@2012-10-11 | ICPT | -0.043% | -3.3% | 2014 |
| HOLI@2008-08-01 | HOLI | 0.038% | 2.9% | 2390 |
| MBI@2004-01-02 | MBI | -0.037% | -2.8% | 2517 |
| TSRO@2012-06-28 |  | 0.036% | 2.7% | 1407 |
| WATT@2014-03-28 | WATT | 0.035% | 2.7% | 669 |
| MED@2004-01-02 | MED | -0.033% | -2.5% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.033% | -2.5% | 1742 |
| ITCI@2014-01-31 | ITCI | 0.031% | 2.3% | 1595 |
| SAH@2004-01-02 | SAH | 0.030% | 2.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00127 | 281.1% | -0.3579% | -2.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00210 | 168.1% | 0.3537% | 2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00177 | 193.5% | 0.3434% | 2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00137 | 230.9% | -0.3152% | -2.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00208 | -87.3% | -0.1819% | -1.4% | yes |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00248 | -72.0% | -0.1788% | -1.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00146 | 110.5% | 0.1617% | 1.2% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00183 | 84.4% | 0.1547% | 1.2% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00193 | 72.4% | -0.1394% | -1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00080 | 172.2% | -0.1376% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.05 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **14,310**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
