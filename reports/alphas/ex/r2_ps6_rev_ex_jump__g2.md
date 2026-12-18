# r2_ps6_rev_ex_jump__g2

PS6 main with gamma = 2 (is the gamma plateau still rising?).

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.98 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.10 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.40 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.66 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 13.3% |
| cost-model cost a year | 4.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.75% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.78 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.97 | 0.78 |
| residual Sharpe after momentum and reversal | 0.68 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.79 |
| rank IC x 100 | 0.01 | 0.12 |
| IC t-stat | 0.10 | 0.65 |
| P&L t-stat, gross, unsmoothed | 2.40 | 2.01 |
| Sharpe, gross, best-net half-life | 0.54 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.53 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.97 | **0.68** | 0.02 | 0.73 | 0.89 |
| unsmoothed (h0) | 0.97 | 0.68 | 0.02 | 0.73 | 0.89 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.33 | 0.01 | -0.12 | 0.07 | 0.22 | -0.42 | -0.47 | -0.15 | -0.30 | 0.22 | 0.30 | 0.22 | 0.21 | -0.10 | 0.53 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.66 | 0.97 | -4.77% | 7.31% | 58.1% |
| 2 | -0.62 | 0.90 | -1.80% | 4.16% | 33.0% |
| 5 | -0.27 | 0.83 | -0.80% | 2.99% | 23.7% |
| 10 | -0.08 | 0.74 | -0.25% | 2.25% | 17.9% |
| 20 | -0.06 | 0.54 | -0.20% | 1.67% | 13.3% |
| 40 | -0.14 | 0.31 | -0.46% | 1.25% | 9.9% |
| 60 | -0.20 | 0.18 | -0.69% | 1.07% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.05 | 0.01 | -0.05 | -0.07 | -0.08 | -0.05 | -0.01 | 0.04 | 0.13 | 0.08 | 0.04 | 0.01 | -0.05 | -0.07 | -0.07 | -0.13 | -0.15 | -0.16 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 2.23 | -3.07 | 2.23 | -3.07 | 1.77 | 0.82 |
| 2013 | 0.45 | 3.63 | -2.31 | 3.63 | -2.31 | 0.63 | -0.58 |
| 2014 | -0.16 | -0.23 | -4.55 | -0.23 | -4.55 | -0.87 | -1.64 |
| 2015 | -0.19 | 0.62 | -2.98 | 0.62 | -2.98 | -0.73 | -1.36 |
| 2016 | -0.61 | -0.95 | -4.69 | -0.95 | -4.69 | 1.01 | 0.14 |
| 2017 | 0.35 | 1.78 | -2.69 | 1.78 | -2.69 | 1.53 | 0.52 |
| 2018 | 0.01 | 0.49 | -3.56 | 0.49 | -3.56 | -0.12 | -0.99 |
| 2019 | -0.52 | -0.35 | -4.18 | -0.35 | -4.18 | 2.12 | 1.31 |
| 2020 | 0.55 | 2.33 | 1.16 | 2.33 | 1.16 | 0.59 | 0.30 |
| 2021 | 0.16 | 0.70 | -1.50 | 0.70 | -1.50 | 0.85 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.97

- Top 1% of name-days: 66% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 2.74% against 2.79%).
- Against the market: long side 1.41% a year (Sharpe 0.95), short side 1.39% (Sharpe 0.92; positive = its names lagged the market); long share 50%. Raw: long 9.28%, short -6.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.54% | 0.46 | 0.34 |
| mid | 43% | 1.21% | 0.98 | 0.34 |
| high | 37% | 1.04% | 0.88 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.042% | -1.5% | 588 |
| MGNX@2013-10-10 | MGNX | 0.034% | 1.2% | 1742 |
| ICPT@2012-10-11 | ICPT | -0.033% | -1.2% | 2013 |
| BWS@2004-01-02 | CAL | 0.028% | 1.0% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.027% | 1.0% | 2390 |
| WFR@2004-01-02 | SUNE | 0.027% | 1.0% | 671 |
| LRN@2007-12-13 | LRN | -0.027% | -0.9% | 2517 |
| GCO@2004-01-02 | GCO | 0.026% | 0.9% | 2517 |
| BZH@2004-01-02 | BZH | 0.026% | 0.9% | 2307 |
| CAKE@2004-01-02 | CAKE | 0.025% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00076 | 281.1% | -0.2142% | -0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00146 | 121.7% | -0.1771% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00160 | 99.8% | -0.1600% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00090 | 171.6% | 0.1548% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00093 | 140.1% | 0.1307% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00060 | 199.7% | -0.1205% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00079 | 145.0% | 0.1148% | 0.4% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00175 | -61.9% | 0.1084% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00045 | 230.9% | 0.1037% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00095 | 109.7% | 0.1037% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | 0.06 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **9,046**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
