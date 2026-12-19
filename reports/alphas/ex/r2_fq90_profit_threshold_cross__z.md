# r2_fq90_profit_threshold_cross__z

As the catalogue form, z-scored so the exp decay grades the bet.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.04** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.20 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.06 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2153% / 40% / 294% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.29 |
| IC t-stat (Newey-West, 10 lags) | -0.90 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0029 / 1.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.12 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.67% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.12% / 0.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | -0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.04 | -0.04 |
| residual Sharpe after momentum and reversal | -0.20 | -0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | -0.02 |
| rank IC x 100 | -0.17 | 0.04 |
| IC t-stat | -0.90 | 0.27 |
| P&L t-stat, gross, unsmoothed | 0.12 | -0.13 |
| Sharpe, gross, best-net half-life | 0.03 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.22 |
| best-net half-life | 2 | 0 |
| style R² | 0.26 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.04 | **-0.20** | 0.39 | 0.03 | 0.24 |
| unsmoothed (h0) | 0.04 | -0.20 | 0.39 | 0.03 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | 0.12 | -0.02 | 0.01 | 0.04 | 0.45 | -0.06 | 0.20 | 0.06 | -0.19 | -0.27 | -0.09 | -0.19 | 0.26 | 0.26 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.04 | -0.74% | 0.63% | 5.0% |
| 2 | -0.19 | 0.03 | -0.67% | 0.51% | 4.0% |
| 5 | -0.23 | -0.03 | -0.81% | 0.46% | 3.7% |
| 10 | -0.27 | -0.08 | -0.95% | 0.43% | 3.4% |
| 20 | -0.32 | -0.13 | -1.09% | 0.40% | 3.2% |
| 40 | -0.33 | -0.14 | -1.04% | 0.37% | 2.9% |
| 60 | -0.32 | -0.12 | -0.95% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.14 | -0.15 | -0.13 | -0.15 | -0.15 | -0.17 | -0.16 | -0.18 | -0.21 | -0.19 | -0.19 | -0.17 | -0.20 | -0.17 | -0.16 | -0.16 | -0.15 | -0.13 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.94 | 1.32 | 1.09 | 1.32 | 1.09 | 1.48 | 1.28 |
| 2013 | -0.12 | -0.71 | -1.07 | -0.71 | -1.07 | -0.91 | -1.22 |
| 2014 | -0.88 | -0.69 | -1.00 | -0.69 | -1.00 | -0.79 | -1.05 |
| 2015 | -0.94 | 0.87 | 0.65 | 0.87 | 0.65 | 0.85 | 0.66 |
| 2016 | 0.20 | -1.93 | -2.13 | -1.93 | -2.13 | -1.92 | -2.09 |
| 2017 | -0.42 | -0.29 | -0.62 | -0.29 | -0.62 | -0.32 | -0.59 |
| 2018 | 0.51 | 0.08 | -0.23 | 0.08 | -0.23 | -0.05 | -0.31 |
| 2019 | 0.09 | 0.46 | 0.20 | 0.46 | 0.20 | 0.56 | 0.33 |
| 2020 | -0.93 | -0.30 | -0.49 | -0.30 | -0.49 | -0.27 | -0.44 |
| 2021 | 1.73 | 1.52 | 1.26 | 1.52 | 1.26 | 1.43 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.04

- Top 1% of name-days: -2153% of the gross P&L (40% of the absolute contributions); top 10 names: 294%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.20% against 0.14%).
- Against the market: long side -0.20% a year (Sharpe -0.08), short side 0.33% (Sharpe 0.08; positive = its names lagged the market); long share -166%. Raw: long 7.67%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -215% | -0.30% | -0.14 | 0.35 |
| mid | -95% | -0.13% | -0.06 | 0.34 |
| high | 410% | 0.56% | 0.33 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | 0.177% | 128.6% | 147 |
| MARA@2014-07-28 | MARA | 0.173% | 125.7% | 251 |
| ANR@2005-02-15 | ANR | 0.166% | 120.7% | 564 |
| AMD@2004-01-02 | AMD | 0.153% | 111.0% | 1532 |
| SM@2004-01-02 | SM | -0.151% | -110.0% | 2307 |
| BCEI@2011-12-15 |  | 0.133% | 96.9% | 1590 |
| MFRM@2011-11-18 |  | -0.129% | -93.4% | 965 |
| CVI@2007-10-23 | CVI | -0.124% | -89.9% | 2517 |
| MVSN@2004-01-02 |  | 0.116% | 84.2% | 1196 |
| VIRT@2015-04-16 | VIRT | -0.110% | -80.0% | 1219 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.01145 | 114.4% | -1.3098% | -95.3% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01535 | 55.4% | 0.8500% | 61.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00951 | 83.0% | -0.7887% | -57.4% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | -0.01595 | -43.3% | 0.6903% | 50.2% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00844 | 75.0% | -0.6328% | -46.0% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.01374 | -44.4% | 0.6095% | 44.3% |  |
| 2020-03-19 | RRR@2016-04-27 | RRR | -0.01121 | 53.7% | -0.6025% | -43.8% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.01120 | -50.5% | 0.5656% | 41.1% |  |
| 2015-07-21 | LOCK@2012-10-03 | LOCK | -0.01046 | -49.3% | 0.5151% | 37.5% |  |
| 2015-05-15 | NYLD@2013-07-17 | NYLD | -0.01030 | -48.8% | 0.5028% | 36.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.14 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **91,086**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
