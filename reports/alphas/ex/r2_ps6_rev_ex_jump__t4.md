# r2_ps6_rev_ex_jump__t4

PS6 main with jump threshold |z| > 4.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.59 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.26 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.22 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.49 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 13.3% |
| cost-model cost a year | 4.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 0.84% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.75 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.91 | 0.75 |
| residual Sharpe after momentum and reversal | 0.59 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.76 |
| rank IC x 100 | 0.04 | 0.15 |
| IC t-stat | 0.26 | 0.79 |
| P&L t-stat, gross, unsmoothed | 2.22 | 1.90 |
| Sharpe, gross, best-net half-life | 0.57 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.04 |
| best-net half-life | 20 | 20 |
| style R² | 0.55 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.59** | 0.02 | 0.82 | 0.94 |
| unsmoothed (h0) | 0.91 | 0.59 | 0.02 | 0.82 | 0.94 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.34 | 0.01 | -0.12 | 0.07 | 0.23 | -0.42 | -0.48 | -0.14 | -0.32 | 0.21 | 0.30 | 0.22 | 0.22 | -0.09 | 0.55 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.49 | 0.91 | -4.73% | 7.37% | 58.5% |
| 2 | -0.51 | 0.86 | -1.63% | 4.16% | 33.0% |
| 5 | -0.17 | 0.81 | -0.57% | 2.99% | 23.7% |
| 10 | 0.01 | 0.76 | 0.04% | 2.26% | 17.9% |
| 20 | 0.02 | 0.57 | 0.07% | 1.68% | 13.3% |
| 40 | -0.08 | 0.32 | -0.31% | 1.26% | 10.0% |
| 60 | -0.16 | 0.18 | -0.62% | 1.09% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.08 | 0.05 | -0.02 | -0.06 | -0.07 | -0.03 | 0.02 | 0.05 | 0.12 | 0.08 | 0.03 | -0.04 | -0.08 | -0.06 | -0.04 | -0.10 | -0.12 | -0.12 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 2.38 | -2.70 | 2.38 | -2.70 | 2.14 | 1.28 |
| 2013 | 0.46 | 3.29 | -2.39 | 3.29 | -2.39 | 0.55 | -0.56 |
| 2014 | -0.24 | -0.43 | -4.19 | -0.43 | -4.19 | -0.84 | -1.50 |
| 2015 | -0.25 | 0.31 | -3.07 | 0.31 | -3.07 | -1.05 | -1.63 |
| 2016 | -0.59 | -0.80 | -4.29 | -0.80 | -4.29 | 1.23 | 0.45 |
| 2017 | 0.41 | 1.54 | -2.73 | 1.54 | -2.73 | 1.30 | 0.39 |
| 2018 | 0.10 | 0.72 | -3.20 | 0.72 | -3.20 | 0.05 | -0.75 |
| 2019 | -0.48 | -0.34 | -3.94 | -0.34 | -3.94 | 2.17 | 1.41 |
| 2020 | 0.55 | 2.17 | 1.12 | 2.17 | 1.12 | 0.60 | 0.35 |
| 2021 | 0.22 | 0.85 | -1.15 | 0.85 | -1.15 | 1.05 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: 64% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 2.87% against 2.90%).
- Against the market: long side 1.50% a year (Sharpe 0.89), short side 1.40% (Sharpe 0.88; positive = its names lagged the market); long share 52%. Raw: long 9.38%, short -6.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.60% | 0.49 | 0.34 |
| mid | 39% | 1.14% | 0.86 | 0.34 |
| high | 40% | 1.16% | 0.89 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.037% | -1.3% | 2013 |
| GME@2004-01-02 | GME | -0.037% | -1.3% | 2285 |
| TLRY@2018-07-19 | TLRY | -0.035% | -1.2% | 588 |
| BWS@2004-01-02 | CAL | 0.031% | 1.1% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.031% | 1.1% | 1742 |
| CHRS@2014-11-06 | CHRS | 0.030% | 1.0% | 1491 |
| HOLI@2008-08-01 | HOLI | 0.029% | 1.0% | 2390 |
| CWEI@2004-01-02 |  | -0.026% | -0.9% | 1338 |
| LRN@2007-12-13 | LRN | -0.026% | -0.9% | 2517 |
| PLNT@2015-08-06 | PLNT | 0.025% | 0.9% | 1342 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00078 | 281.1% | -0.2183% | -0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00146 | 121.7% | -0.1781% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00160 | 99.8% | -0.1600% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00090 | 171.6% | 0.1537% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00148 | 95.2% | -0.1411% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00096 | 140.1% | 0.1343% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00064 | 199.7% | -0.1288% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00079 | 145.0% | 0.1149% | 0.4% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00181 | -61.9% | 0.1119% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00093 | 119.6% | 0.1110% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.02 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **9,564**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
