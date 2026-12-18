# r2_fc8_profit_trend__twin

Twin-momentum style (FC8 e): for NI / equity[1], NI / assets[1], CFO / assets[1] and op income / assets[1], the mean of the last 2 quarters minus the mean of the last 8; mean of the centred ranks (at least 2).

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -82% / 13% / 9% |
| rank IC (1 session ahead), mean | 0.0062 |
| IC information ratio, annualised | 2.37 |
| IC t-stat (Newey-West, 10 lags) | 7.14 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0062 / 7.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 0.56% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.35 |
| residual Sharpe after momentum and reversal | 0.40 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.39 |
| rank IC x 100 | 0.62 | 0.66 |
| IC t-stat | 7.14 | 6.58 |
| P&L t-stat, gross, unsmoothed | 1.74 | 1.08 |
| Sharpe, gross, best-net half-life | 0.56 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | -0.01 |
| best-net half-life | 0 | 0 |
| style R² | 0.46 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.56 | **0.40** | 0.25 | 0.01 | 0.44 |
| unsmoothed (h0) | 0.56 | 0.40 | 0.25 | 0.01 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.17 | 0.06 | -0.01 | -0.01 | -0.04 | 0.60 | -0.04 | 0.21 | 0.16 | -0.24 | -0.23 | -0.08 | -0.13 | 0.35 | 0.46 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.56 | 0.20% | 0.53% | 4.2% |
| 2 | 0.01 | 0.40 | 0.02% | 0.43% | 3.4% |
| 5 | -0.02 | 0.35 | -0.04% | 0.40% | 3.1% |
| 10 | -0.04 | 0.31 | -0.08% | 0.37% | 3.0% |
| 20 | -0.07 | 0.27 | -0.13% | 0.35% | 2.8% |
| 40 | -0.12 | 0.20 | -0.22% | 0.34% | 2.7% |
| 60 | -0.14 | 0.17 | -0.26% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.62 | 0.55 | 0.52 | 0.51 | 0.50 | 0.49 | 0.49 | 0.48 | 0.48 | 0.47 | 0.47 | 0.46 | 0.45 | 0.44 | 0.45 | 0.45 | 0.45 | 0.44 | 0.44 | 0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.37 | 2.57 | 1.99 | 2.57 | 1.99 | 2.57 | 1.99 |
| 2013 | 0.56 | 0.72 | -0.02 | 0.72 | -0.02 | 0.72 | -0.02 |
| 2014 | 0.69 | 1.61 | 0.96 | 1.61 | 0.96 | 1.61 | 0.96 |
| 2015 | 1.23 | 1.85 | 1.40 | 1.85 | 1.40 | 1.85 | 1.40 |
| 2016 | 0.35 | -0.96 | -1.39 | -0.96 | -1.39 | -0.96 | -1.39 |
| 2017 | 0.90 | 0.35 | -0.13 | 0.35 | -0.13 | 0.35 | -0.13 |
| 2018 | 0.45 | 1.33 | 0.75 | 1.33 | 0.75 | 1.33 | 0.75 |
| 2019 | -0.09 | -0.88 | -1.35 | -0.88 | -1.35 | -0.88 | -1.35 |
| 2020 | -0.06 | -0.88 | -1.16 | -0.88 | -1.16 | -0.88 | -1.16 |
| 2021 | 0.79 | 2.08 | 1.66 | 2.08 | 1.66 | 2.08 | 1.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.56

- Top 1% of name-days: -82% of the gross P&L (13% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.06% against 0.98%).
- Against the market: long side 0.40% a year (Sharpe 0.29), short side 0.56% (Sharpe 0.49; positive = its names lagged the market); long share 42%. Raw: long 8.28%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.09% | 0.10 | 0.31 |
| mid | 30% | 0.30% | 0.34 | 0.33 |
| high | 61% | 0.59% | 0.62 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.055% | 5.6% | 2205 |
| TSRO@2012-06-28 |  | -0.050% | -5.1% | 1138 |
| EXAS@2004-01-02 | EXAS | 0.048% | 4.9% | 2127 |
| GME@2004-01-02 | GME | -0.044% | -4.4% | 2285 |
| NVCR@2015-10-02 | NVCR | 0.041% | 4.2% | 1052 |
| TSLA@2010-06-29 | TSLA | 0.040% | 4.1% | 2113 |
| WLL@2004-01-02 | WLL | -0.040% | -4.1% | 1902 |
| LE@2014-04-07 | LE | 0.040% | 4.1% | 1657 |
| STRP@2013-08-01 |  | -0.039% | -4.0% | 565 |
| IMGN@2004-01-02 | IMGN | 0.039% | 4.0% | 1110 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00117 | 295.4% | 0.3463% | 3.5% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00616 | 55.4% | 0.3409% | 3.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00118 | 230.9% | 0.2717% | 2.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00145 | 171.6% | -0.2483% | -2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00107 | 193.5% | -0.2063% | -2.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00105 | 170.8% | -0.1796% | -1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00120 | 145.0% | 0.1747% | 1.8% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00312 | 51.7% | 0.1611% | 1.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00163 | 98.0% | 0.1601% | 1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00093 | 168.1% | -0.1564% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.49 | 0.81 |

## Trials

Trials in this window, every evaluation counted: **49,604**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
