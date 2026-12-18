# r2_ow1_skill_trade_follow__tb_conc

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); skilled minus unskilled, CONC filers only.

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 21% / 9% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.27 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 11% |
| event IC (scored names only), mean / t-stat | 0.0007 / 1.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.03 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 5.1% |
| cost-model cost a year | 2.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.61 | 0.44 |
| residual Sharpe after momentum and reversal | 0.72 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.37 |
| rank IC x 100 | 0.07 | -0.01 |
| IC t-stat | 1.27 | -0.18 |
| P&L t-stat, gross, unsmoothed | 2.03 | 1.51 |
| Sharpe, gross, best-net half-life | 0.55 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | -0.08 |
| best-net half-life | 2 | 2 |
| style R² | 0.03 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.61 | **0.72** | 0.00 | -0.07 | 0.02 |
| unsmoothed (h0) | 0.61 | 0.72 | 0.00 | -0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | -0.02 | 0.04 | -0.00 | -0.04 | -0.00 | 0.15 | -0.03 | 0.01 | -0.00 | -0.05 | -0.05 | -0.07 | -0.02 | 0.03 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.61 | 0.04% | 0.80% | 6.4% |
| 2 | 0.05 | 0.55 | 0.08% | 0.65% | 5.1% |
| 5 | 0.03 | 0.49 | 0.05% | 0.57% | 4.5% |
| 10 | -0.02 | 0.41 | -0.03% | 0.51% | 4.1% |
| 20 | -0.10 | 0.31 | -0.17% | 0.46% | 3.7% |
| 40 | -0.19 | 0.20 | -0.32% | 0.41% | 3.3% |
| 60 | -0.18 | 0.18 | -0.32% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.06 | 0.06 | 0.06 | 0.04 | 0.06 | 0.06 | 0.05 | 0.05 | 0.04 | 0.02 | 0.01 | 0.03 | 0.02 | 0.01 | 0.01 | 0.01 | 0.03 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | -1.59 | -2.33 | -1.59 | -2.33 | -1.51 | -2.13 |
| 2013 | 0.04 | 1.38 | 0.68 | 1.38 | 0.68 | 1.22 | 0.63 |
| 2014 | 0.17 | 1.84 | 1.10 | 1.84 | 1.10 | 1.54 | 0.90 |
| 2015 | 0.02 | -0.66 | -1.24 | -0.66 | -1.24 | -0.65 | -1.14 |
| 2016 | 0.21 | 0.89 | 0.29 | 0.89 | 0.29 | 0.84 | 0.32 |
| 2017 | -0.29 | -0.65 | -1.28 | -0.65 | -1.28 | -0.72 | -1.27 |
| 2018 | 0.10 | 1.05 | 0.37 | 1.05 | 0.37 | 1.01 | 0.42 |
| 2019 | 0.24 | 0.02 | -0.54 | 0.02 | -0.54 | 0.01 | -0.46 |
| 2020 | 0.30 | 2.51 | 2.07 | 2.51 | 2.07 | 2.35 | 1.98 |
| 2021 | 0.18 | 0.42 | -0.12 | 0.42 | -0.12 | 0.49 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.61

- Top 1% of name-days: 79% of the gross P&L (21% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.92% against 1.09%).
- Against the market: long side 0.94% a year (Sharpe 0.50), short side 0.12% (Sharpe 0.06; positive = its names lagged the market); long share 89%. Raw: long 8.79%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.07% | 0.06 | 0.32 |
| mid | 65% | 0.71% | 0.60 | 0.38 |
| high | 29% | 0.31% | 0.36 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.112% | 10.3% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.103% | 9.5% | 985 |
| SM@2004-01-02 | SM | 0.079% | 7.3% | 2307 |
| CSIQ@2006-11-09 | CSIQ | -0.074% | -6.8% | 2142 |
| ZGNX@2010-11-23 | ZGNX | -0.067% | -6.1% | 1574 |
| CD@2004-01-02 | CAR | 0.064% | 5.9% | 2517 |
| BCRX@2004-01-02 | BCRX | 0.064% | 5.9% | 987 |
| GPRE@2006-03-15 | GPRE | -0.064% | -5.9% | 1869 |
| PRTA@2012-12-21 | PRTA | -0.063% | -5.8% | 1911 |
| HOME@2016-08-04 |  | -0.061% | -5.6% | 670 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00306 | 172.2% | -0.5264% | -4.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00215 | 230.9% | 0.4963% | 4.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00194 | 199.7% | -0.3867% | -3.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00293 | 130.4% | -0.3825% | -3.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00240 | 146.0% | -0.3503% | -3.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00302 | 110.5% | 0.3343% | 3.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00274 | 114.4% | 0.3139% | 2.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00290 | 103.9% | 0.3010% | 2.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00208 | 134.8% | 0.2804% | 2.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00289 | 95.9% | 0.2776% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.07 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **17,502**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
