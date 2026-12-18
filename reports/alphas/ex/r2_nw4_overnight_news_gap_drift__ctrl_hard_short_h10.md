# r2_nw4_overnight_news_gap_drift__ctrl_hard_short_h10

Control: as __ctrl_hard_short held 10 sessions.

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.83 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -158% / 19% / -29% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 1.20 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | -0.0056 / -2.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.94 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 0.00% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.75 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.75 |
| residual Sharpe after momentum and reversal | 0.72 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.83 |
| rank IC x 100 | 0.16 | 0.13 |
| IC t-stat | 1.20 | 1.07 |
| P&L t-stat, gross, unsmoothed | 2.21 | 2.24 |
| Sharpe, gross, best-net half-life | 0.18 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.74 | **0.72** | 0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.74 | 0.72 | 0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | -0.14 | 0.16 | -0.18 | -0.20 | -0.02 | -0.02 | -0.05 | 0.08 | 0.01 | 0.08 | 0.20 | 0.07 | -0.11 | 0.14 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.94 | 0.74 | -1.44% | 2.33% | 18.5% |
| 2 | -0.65 | 0.70 | -0.96% | 1.74% | 13.8% |
| 5 | -0.57 | 0.58 | -0.81% | 1.38% | 10.9% |
| 10 | -0.46 | 0.45 | -0.65% | 1.04% | 8.3% |
| 20 | -0.36 | 0.32 | -0.53% | 0.76% | 6.0% |
| 40 | -0.26 | 0.24 | -0.42% | 0.56% | 4.5% |
| 60 | -0.24 | 0.18 | -0.42% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.12 | 0.12 | 0.12 | 0.14 | 0.12 | 0.08 | 0.09 | 0.11 | 0.15 | 0.09 | 0.08 | 0.08 | 0.11 | 0.08 | 0.14 | 0.17 | 0.17 | 0.20 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 0.92 | -1.10 | 0.92 | -1.10 | -0.25 | -0.73 |
| 2013 | -0.43 | 0.10 | -2.00 | 0.10 | -2.00 | -2.97 | -3.53 |
| 2014 | 0.54 | -0.29 | -2.11 | -0.29 | -2.11 | -1.50 | -1.89 |
| 2015 | 0.30 | 0.31 | -1.40 | 0.31 | -1.40 | -0.50 | -0.99 |
| 2016 | -0.33 | 1.85 | 0.29 | 1.85 | 0.29 | 1.57 | 1.20 |
| 2017 | 0.76 | 0.71 | -1.40 | 0.71 | -1.40 | 1.80 | 1.30 |
| 2018 | 0.53 | 1.58 | -0.25 | 1.58 | -0.25 | 2.53 | 2.05 |
| 2019 | 0.31 | -1.44 | -3.20 | -1.44 | -3.20 | -0.02 | -0.49 |
| 2020 | 0.47 | 1.80 | 0.53 | 1.80 | 0.53 | 0.29 | -0.09 |
| 2021 | -0.46 | 1.26 | -0.18 | 1.26 | -0.18 | 0.35 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.74

- Top 1% of name-days: -158% of the gross P&L (19% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.19% against 1.14%).
- Against the market: long side 0.00% a year (Sharpe 0.00), short side 1.15% (Sharpe 0.65; positive = its names lagged the market); long share 0%. Raw: long 7.87%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.11% | -0.12 | 0.25 |
| mid | 71% | 0.80% | 0.82 | 0.32 |
| high | 39% | 0.44% | 0.49 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.090% | -7.9% | 2014 |
| NVAX@2004-01-02 | NVAX | -0.055% | -4.8% | 985 |
| AAPL@2004-01-02 | AAPL | -0.050% | -4.4% | 2517 |
| TGTX@2013-05-30 | TGTX | -0.050% | -4.4% | 1579 |
| ARNA@2004-01-02 | ARNA | 0.047% | 4.1% | 1614 |
| ARQL@2004-01-02 |  | -0.045% | -4.0% | 169 |
| ARIA@2004-01-02 |  | 0.044% | 3.9% | 1257 |
| FB@2012-05-18 | FB | -0.044% | -3.8% | 2162 |
| SAI@2006-10-13 | LDOS | -0.043% | -3.8% | 2517 |
| MTSC@2004-01-02 |  | -0.043% | -3.8% | 2348 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00269 | 281.1% | -0.7559% | -6.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00214 | 193.5% | -0.4140% | -3.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00237 | 124.5% | -0.2953% | -2.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00280 | 103.9% | -0.2913% | -2.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00206 | 134.8% | -0.2774% | -2.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00219 | 121.7% | -0.2660% | -2.3% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00287 | 72.0% | -0.2068% | -1.8% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00246 | 83.9% | -0.2061% | -1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00069 | 295.4% | 0.2026% | 1.8% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | -0.00265 | 66.3% | -0.1761% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.10 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **42,380**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
