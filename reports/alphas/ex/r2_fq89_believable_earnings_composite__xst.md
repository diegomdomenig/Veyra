# r2_fq89_believable_earnings_composite__xst

The composite of CBOP / A_lag, cash backing, -loss frequency and -serial special items, at least 2 present (without the stock-pay burden and tax-backed earnings).

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.95 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.14 / 1.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -39% / 11% / 13% |
| rank IC (1 session ahead), mean | 0.0068 |
| IC information ratio, annualised | 2.68 |
| IC t-stat (Newey-West, 10 lags) | 7.62 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0068 / 7.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.66 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.58 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.92% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.62% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.97 | 0.24 |
| residual Sharpe after momentum and reversal | 0.95 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 0.37 |
| rank IC x 100 | 0.68 | 0.92 |
| IC t-stat | 7.62 | 5.80 |
| P&L t-stat, gross, unsmoothed | 2.66 | 0.66 |
| Sharpe, gross, best-net half-life | 0.97 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 | 0.06 |
| best-net half-life | 0 | 0 |
| style R² | 0.34 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.97 | **0.95** | 0.11 | -0.03 | 0.11 |
| unsmoothed (h0) | 0.97 | 0.95 | 0.11 | -0.03 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.17 | -0.19 | 0.07 | 0.05 | -0.19 | 0.26 | 0.08 | 0.26 | 0.14 | -0.13 | -0.31 | 0.15 | -0.26 | 0.14 | 0.34 | 0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.58 | 0.97 | 0.92% | 0.36% | 2.9% |
| 2 | 0.53 | 0.88 | 0.84% | 0.30% | 2.4% |
| 5 | 0.49 | 0.83 | 0.77% | 0.28% | 2.2% |
| 10 | 0.46 | 0.79 | 0.71% | 0.27% | 2.1% |
| 20 | 0.46 | 0.79 | 0.71% | 0.26% | 2.1% |
| 40 | 0.49 | 0.82 | 0.75% | 0.25% | 2.0% |
| 60 | 0.52 | 0.85 | 0.79% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.68 | 0.66 | 0.65 | 0.64 | 0.63 | 0.63 | 0.63 | 0.62 | 0.62 | 0.61 | 0.61 | 0.60 | 0.60 | 0.59 | 0.60 | 0.60 | 0.60 | 0.60 | 0.60 | 0.59 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | -0.35 | -0.78 | -0.35 | -0.78 | -0.35 | -0.78 |
| 2013 | 0.09 | -1.18 | -1.68 | -1.18 | -1.68 | -1.18 | -1.68 |
| 2014 | 0.92 | 0.78 | 0.31 | 0.78 | 0.31 | 0.78 | 0.31 |
| 2015 | 1.00 | 3.18 | 2.76 | 3.18 | 2.76 | 3.18 | 2.76 |
| 2016 | 0.40 | 0.81 | 0.37 | 0.81 | 0.37 | 0.81 | 0.37 |
| 2017 | 0.84 | 0.81 | 0.36 | 0.81 | 0.36 | 0.81 | 0.36 |
| 2018 | 1.19 | 3.04 | 2.63 | 3.04 | 2.63 | 3.04 | 2.63 |
| 2019 | 0.28 | -0.20 | -0.63 | -0.20 | -0.63 | -0.20 | -0.63 |
| 2020 | 0.19 | -0.32 | -0.64 | -0.32 | -0.64 | -0.32 | -0.64 |
| 2021 | 1.45 | 2.72 | 2.43 | 2.72 | 2.43 | 2.72 | 2.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.97

- Top 1% of name-days: -39% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 1.77% against 1.54%).
- Against the market: long side 0.89% a year (Sharpe 0.72), short side 0.62% (Sharpe 0.55; positive = its names lagged the market); long share 59%. Raw: long 8.77%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.82% | 1.02 | 0.31 |
| mid | 27% | 0.42% | 0.53 | 0.33 |
| high | 19% | 0.29% | 0.33 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.053% | -3.4% | 2285 |
| MED@2004-01-02 | MED | 0.052% | 3.4% | 2465 |
| NVDA@2004-01-02 | NVDA | 0.052% | 3.4% | 2517 |
| UBNT@2011-10-14 | UI | 0.050% | 3.3% | 2307 |
| MPWR@2004-11-19 | MPWR | 0.047% | 3.1% | 2468 |
| SEDG@2015-03-26 | SEDG | 0.046% | 3.0% | 1449 |
| MANH@2004-01-02 | MANH | 0.044% | 2.9% | 2480 |
| ALNY@2004-05-28 | ALNY | -0.042% | -2.8% | 2517 |
| AMBA@2012-10-10 | AMBA | 0.041% | 2.7% | 2078 |
| TSLA@2010-06-29 | TSLA | -0.039% | -2.5% | 2478 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00130 | 171.6% | -0.2236% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00075 | 193.5% | -0.1459% | -0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00098 | 145.0% | -0.1425% | -0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00096 | 146.0% | 0.1403% | 0.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00135 | 99.8% | 0.1349% | 0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00078 | 172.2% | -0.1339% | -0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00116 | 110.5% | -0.1285% | -0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00105 | 121.7% | -0.1277% | -0.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00123 | 103.9% | -0.1274% | -0.8% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00181 | -69.2% | -0.1250% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.75 | 0.62 | 0.68 |

## Trials

Trials in this window, every evaluation counted: **89,595**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
