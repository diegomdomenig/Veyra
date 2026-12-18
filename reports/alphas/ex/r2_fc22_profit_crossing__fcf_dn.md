# r2_fc22_profit_crossing__fcf_dn

Down-crossings only: cfo_ttm - capex_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; score +-min(|x| / assets[1] / 0.04, 1); held 120 sessions; up-events and other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.67 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.69 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -210% / 32% / -4% |
| rank IC (1 session ahead), mean | -0.0028 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.70 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0044 / 1.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.41 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | 1.00% |
| daily turnover | 5.0% |
| cost-model cost a year | 2.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 1.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.42 |
| residual Sharpe after momentum and reversal | 0.67 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.38 |
| rank IC x 100 | -0.28 | 0.11 |
| IC t-stat | -1.70 | 0.97 |
| P&L t-stat, gross, unsmoothed | 2.41 | 1.29 |
| Sharpe, gross, best-net half-life | 0.76 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.16 |
| best-net half-life | 0 | 0 |
| style R² | 0.10 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.67** | 0.12 | 0.02 | 0.05 |
| unsmoothed (h0) | 0.76 | 0.67 | 0.12 | 0.02 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | -0.04 | -0.02 | -0.02 | -0.04 | 0.19 | -0.03 | -0.05 | 0.16 | -0.03 | -0.07 | 0.09 | -0.06 | 0.07 | 0.10 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.41 | 0.76 | 1.00% | 0.63% | 5.0% |
| 2 | 0.20 | 0.51 | 0.49% | 0.49% | 3.9% |
| 5 | 0.09 | 0.38 | 0.22% | 0.44% | 3.5% |
| 10 | 0.02 | 0.30 | 0.04% | 0.41% | 3.2% |
| 20 | -0.05 | 0.23 | -0.11% | 0.37% | 3.0% |
| 40 | -0.14 | 0.15 | -0.29% | 0.34% | 2.7% |
| 60 | -0.21 | 0.09 | -0.41% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.28 | -0.29 | -0.30 | -0.31 | -0.29 | -0.27 | -0.29 | -0.30 | -0.34 | -0.36 | -0.37 | -0.36 | -0.38 | -0.38 | -0.40 | -0.40 | -0.40 | -0.39 | -0.40 | -0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.35 | -0.02 | -0.46 | -0.02 | -0.46 | -0.02 | -0.46 |
| 2013 | -0.44 | 2.12 | 1.67 | 2.12 | 1.67 | 2.12 | 1.67 |
| 2014 | -0.43 | 1.03 | 0.57 | 1.03 | 0.57 | 1.03 | 0.57 |
| 2015 | -1.10 | 0.69 | 0.34 | 0.69 | 0.34 | 0.69 | 0.34 |
| 2016 | 0.58 | 0.61 | 0.24 | 0.61 | 0.24 | 0.61 | 0.24 |
| 2017 | -0.04 | 2.95 | 2.53 | 2.95 | 2.53 | 2.95 | 2.53 |
| 2018 | -0.19 | 1.05 | 0.67 | 1.05 | 0.67 | 1.05 | 0.67 |
| 2019 | -0.67 | 0.31 | -0.05 | 0.31 | -0.05 | 0.31 | -0.05 |
| 2020 | 0.11 | -0.79 | -1.04 | -0.79 | -1.04 | -0.79 | -1.04 |
| 2021 | -0.27 | 1.54 | 1.20 | 1.54 | 1.20 | 1.54 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: -210% of the gross P&L (32% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.61% against 1.88%).
- Against the market: long side 0.85% a year (Sharpe 0.58), short side 1.03% (Sharpe 0.36; positive = its names lagged the market); long share 45%. Raw: long 8.72%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 1.01% | 0.59 | 0.40 |
| mid | 24% | 0.46% | 0.28 | 0.33 |
| high | 22% | 0.42% | 0.30 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | -0.127% | -6.8% | 944 |
| HUN@2005-02-11 | HUN | -0.108% | -5.7% | 2517 |
| LCC@2005-09-27 | AAL | -0.104% | -5.5% | 2516 |
| PCG@2004-01-02 | PCG | 0.094% | 5.0% | 2517 |
| PBF@2012-12-13 | PBF | -0.092% | -4.9% | 1974 |
| ADPT@2014-06-25 | ADPT | 0.090% | 4.8% | 442 |
| CDIS@2004-01-02 | HLX | 0.089% | 4.7% | 1968 |
| FGEN@2014-11-14 | FGEN | -0.087% | -4.6% | 1552 |
| CLF@2004-01-02 | CLF | 0.086% | 4.6% | 2223 |
| TWGP@2004-10-21 | TWGP | 0.084% | 4.4% | 462 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00864 | -68.0% | 0.5876% | 3.1% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.00958 | -60.5% | 0.5798% | 3.1% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00890 | -59.5% | 0.5295% | 2.8% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00645 | 81.1% | -0.5227% | -2.8% |  |
| 2015-10-15 | FPRX@2013-09-18 | FPRX | -0.00792 | 65.2% | -0.5163% | -2.7% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00852 | 55.9% | -0.4763% | -2.5% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00667 | 65.0% | -0.4332% | -2.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00482 | -87.3% | 0.4214% | 2.2% | yes |
| 2020-01-31 | ADNT@2016-10-31 | ADNT | -0.01251 | 33.1% | -0.4139% | -2.2% |  |
| 2014-02-14 | CRAY@2004-01-02 | CRAY | -0.01057 | 39.0% | -0.4122% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.27 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **68,644**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
