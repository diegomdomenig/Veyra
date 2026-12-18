# r2_fc3_fund_breadth__line10

Diagnostic: signal 10 alone as a magnitude ((CFO - NI) / assets[1]), state from t_Q.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.64 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.77 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 14% / 6% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 3.11 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 3.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.57 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.63 | 0.55 |
| residual Sharpe after momentum and reversal | 0.64 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.53 |
| rank IC x 100 | 0.22 | 0.11 |
| IC t-stat | 3.11 | 1.35 |
| P&L t-stat, gross, unsmoothed | 2.06 | 1.72 |
| Sharpe, gross, best-net half-life | 0.74 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.74 | **0.64** | 0.12 | 0.01 | 0.10 |
| unsmoothed (h0) | 0.63 | 0.60 | 0.08 | -0.02 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.07 | 0.21 | 0.01 | -0.02 | 0.06 | 0.25 | -0.06 | 0.10 | 0.03 | -0.27 | -0.24 | -0.28 | -0.25 | 0.20 | 0.21 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.63 | 0.04% | 0.64% | 5.1% |
| 2 | -0.13 | 0.40 | -0.19% | 0.54% | 4.3% |
| 5 | -0.11 | 0.38 | -0.17% | 0.50% | 3.9% |
| 10 | 0.01 | 0.47 | 0.02% | 0.47% | 3.7% |
| 20 | 0.22 | 0.64 | 0.35% | 0.43% | 3.4% |
| 40 | 0.37 | 0.74 | 0.64% | 0.38% | 3.0% |
| 60 | 0.40 | 0.74 | 0.70% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.15 | 0.14 | 0.13 | 0.14 | 0.14 | 0.14 | 0.15 | 0.16 | 0.17 | 0.18 | 0.17 | 0.18 | 0.18 | 0.18 | 0.19 | 0.19 | 0.19 | 0.19 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.64 | 0.15 | 0.60 | -0.12 | 0.74 | 0.27 |
| 2013 | 0.09 | -1.04 | -1.55 | -0.16 | -1.00 | -1.12 | -1.60 |
| 2014 | 0.39 | -0.19 | -0.65 | -0.10 | -0.88 | -0.13 | -0.56 |
| 2015 | 0.09 | -0.49 | -0.93 | -0.72 | -1.39 | -0.44 | -0.86 |
| 2016 | 0.09 | 1.10 | 0.70 | 0.99 | 0.32 | 1.13 | 0.77 |
| 2017 | 0.27 | 1.69 | 1.31 | 1.22 | 0.58 | 1.68 | 1.33 |
| 2018 | 0.89 | 3.22 | 2.88 | 2.85 | 2.26 | 2.99 | 2.68 |
| 2019 | -0.13 | -0.12 | -0.53 | -0.45 | -1.12 | -0.20 | -0.58 |
| 2020 | 0.23 | 0.45 | 0.19 | 0.76 | 0.34 | 0.55 | 0.30 |
| 2021 | 0.23 | 1.32 | 0.96 | 0.80 | 0.26 | 1.26 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.74

- Top 1% of name-days: 1% of the gross P&L (14% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.25% against 1.27%).
- Against the market: long side 1.10% a year (Sharpe 0.70), short side 0.19% (Sharpe 0.16; positive = its names lagged the market); long share 85%. Raw: long 8.95%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.18% | 0.20 | 0.34 |
| mid | 56% | 0.71% | 0.74 | 0.33 |
| high | 30% | 0.38% | 0.46 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.075% | -5.9% | 2285 |
| NFLX@2004-01-02 | NFLX | -0.064% | -5.1% | 2517 |
| CVNA@2017-04-28 | CVNA | -0.059% | -4.7% | 903 |
| TSLA@2010-06-29 | TSLA | 0.059% | 4.7% | 2517 |
| W@2014-10-02 | W | 0.059% | 4.6% | 1574 |
| ADPT@2014-06-25 | ADPT | 0.058% | 4.6% | 442 |
| PANW@2012-07-20 | PANW | 0.053% | 4.2% | 2120 |
| RUN@2015-08-05 | RUN | -0.051% | -4.0% | 1300 |
| DXCM@2005-04-14 | DXCM | 0.049% | 3.8% | 2517 |
| FTNT@2009-11-18 | FTNT | 0.048% | 3.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00161 | 168.1% | 0.2710% | 2.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00231 | 108.0% | 0.2493% | 2.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00239 | 95.9% | -0.2291% | -1.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00233 | 92.4% | -0.2149% | -1.7% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00242 | 86.9% | -0.2101% | -1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00132 | 151.2% | 0.1999% | 1.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00229 | 85.8% | -0.1967% | -1.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00226 | 85.3% | -0.1929% | -1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00081 | 230.9% | -0.1861% | -1.5% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00194 | 91.1% | -0.1766% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.63

- Top 1% of name-days: -8% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.01% against 0.93%).
- Against the market: long side 0.92% a year (Sharpe 0.72), short side 0.02% (Sharpe 0.02; positive = its names lagged the market); long share 97%. Raw: long 8.78%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.45% | 0.56 | 0.35 |
| mid | 24% | 0.22% | 0.27 | 0.33 |
| high | 27% | 0.25% | 0.36 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.076% | -8.2% | 2285 |
| OSTK@2004-01-02 | OSTK | -0.043% | -4.7% | 2181 |
| ANAC@2010-11-24 |  | 0.042% | 4.5% | 568 |
| NFLX@2004-01-02 | NFLX | -0.042% | -4.5% | 2517 |
| OMER@2009-10-08 | OMER | 0.042% | 4.5% | 1742 |
| TSLA@2010-06-29 | TSLA | 0.041% | 4.5% | 2517 |
| CVNA@2017-04-28 | CVNA | -0.041% | -4.4% | 903 |
| ADPT@2014-06-25 | ADPT | 0.039% | 4.2% | 442 |
| PANW@2012-07-20 | PANW | 0.035% | 3.8% | 2120 |
| DXCM@2005-04-14 | DXCM | 0.033% | 3.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00135 | 230.9% | -0.3117% | -3.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00136 | 171.6% | -0.2342% | -2.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00143 | 134.8% | -0.1933% | -2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00107 | 168.1% | 0.1795% | 1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00108 | 151.2% | 0.1627% | 1.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00120 | 130.4% | -0.1568% | -1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00147 | 103.9% | -0.1528% | -1.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00139 | 108.0% | 0.1503% | 1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00088 | 170.8% | -0.1500% | -1.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00118 | 124.5% | -0.1466% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.24 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **21,898**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
