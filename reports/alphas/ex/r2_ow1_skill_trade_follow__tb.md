# r2_ow1_skill_trade_follow__tb

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); skilled minus unskilled: +tau for sk >= 0.8, -tau for sk <= 0.2.

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 19% / 2% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 3.26 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 3.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.98 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.00% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 0.43% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.43 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.62 | 0.43 |
| residual Sharpe after momentum and reversal | 0.70 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.39 |
| rank IC x 100 | 0.16 | 0.12 |
| IC t-stat | 3.26 | 2.44 |
| P&L t-stat, gross, unsmoothed | 1.98 | 1.40 |
| Sharpe, gross, best-net half-life | 0.51 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | -0.15 |
| best-net half-life | 5 | 5 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.62 | **0.70** | -0.01 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.62 | 0.70 | -0.01 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | -0.05 | 0.06 | -0.02 | -0.02 | -0.03 | 0.11 | -0.03 | -0.00 | 0.00 | 0.01 | 0.00 | 0.01 | -0.06 | 0.02 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.62 | -0.13% | 0.87% | 6.9% |
| 2 | -0.01 | 0.56 | -0.02% | 0.67% | 5.3% |
| 5 | -0.00 | 0.51 | -0.00% | 0.58% | 4.6% |
| 10 | -0.07 | 0.41 | -0.11% | 0.51% | 4.1% |
| 20 | -0.15 | 0.30 | -0.24% | 0.46% | 3.6% |
| 40 | -0.15 | 0.27 | -0.23% | 0.41% | 3.2% |
| 60 | -0.08 | 0.32 | -0.13% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.17 | 0.18 | 0.17 | 0.17 | 0.15 | 0.14 | 0.14 | 0.14 | 0.12 | 0.11 | 0.09 | 0.10 | 0.12 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | -0.20 | -1.10 | -0.20 | -1.10 | -0.03 | -0.65 |
| 2013 | 0.16 | 2.26 | 1.43 | 2.26 | 1.43 | 2.01 | 1.44 |
| 2014 | 0.29 | 1.92 | 1.11 | 1.92 | 1.11 | 1.73 | 1.13 |
| 2015 | 0.24 | -0.47 | -1.22 | -0.47 | -1.22 | -0.28 | -0.82 |
| 2016 | 0.25 | -0.32 | -1.03 | -0.32 | -1.03 | -0.34 | -0.87 |
| 2017 | -0.11 | -1.39 | -2.08 | -1.39 | -2.08 | -1.31 | -1.84 |
| 2018 | 0.19 | 1.14 | 0.38 | 1.14 | 0.38 | 0.91 | 0.34 |
| 2019 | 0.23 | 0.06 | -0.58 | 0.06 | -0.58 | -0.23 | -0.70 |
| 2020 | 0.16 | 1.94 | 1.39 | 1.94 | 1.39 | 1.61 | 1.20 |
| 2021 | 0.43 | 1.00 | 0.39 | 1.00 | 0.39 | 0.82 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.62

- Top 1% of name-days: 19% of the gross P&L (19% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 0.90% against 1.00%).
- Against the market: long side 0.43% a year (Sharpe 0.26), short side 0.55% (Sharpe 0.31; positive = its names lagged the market); long share 44%. Raw: long 8.29%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.04% | 0.04 | 0.34 |
| mid | 62% | 0.62% | 0.61 | 0.37 |
| high | 34% | 0.34% | 0.42 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.084% | 8.4% | 985 |
| SM@2004-01-02 | SM | 0.073% | 7.4% | 2307 |
| CSIQ@2006-11-09 | CSIQ | -0.072% | -7.2% | 2142 |
| GPRE@2006-03-15 | GPRE | -0.062% | -6.2% | 1869 |
| INSM@2004-01-02 | INSM | 0.058% | 5.8% | 2055 |
| PRTA@2012-12-21 | PRTA | -0.056% | -5.6% | 1911 |
| LJPC@2004-01-02 | LJPC | -0.053% | -5.3% | 652 |
| ZGNX@2010-11-23 | ZGNX | -0.051% | -5.1% | 1574 |
| CD@2004-01-02 | CAR | 0.050% | 5.0% | 2517 |
| CRC@2014-12-01 | CRC | 0.049% | 4.9% | 943 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00261 | 172.2% | -0.4489% | -4.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00227 | 114.4% | 0.2598% | 2.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00248 | 103.9% | 0.2575% | 2.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00193 | 130.4% | -0.2519% | -2.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00220 | 112.4% | 0.2473% | 2.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00267 | 92.5% | -0.2469% | -2.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00241 | 95.9% | 0.2314% | 2.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00266 | 85.3% | 0.2268% | 2.3% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00243 | 92.8% | 0.2252% | 2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00097 | 230.9% | 0.2231% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.23 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **17,180**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
