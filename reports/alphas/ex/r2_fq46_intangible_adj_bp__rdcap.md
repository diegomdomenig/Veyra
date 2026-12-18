# r2_fq46_intangible_adj_bp__rdcap

R&D capital yield: ind(R&D capital / market cap), 0 for firms without R&D.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.86 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.88 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 107% / 13% / 7% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.38 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 47% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.81 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.63 |
| Sharpe, net, traded one session later | 0.58 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 1.42% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.90% / 0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.76 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.91 | 0.76 |
| residual Sharpe after momentum and reversal | 0.86 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.68 |
| rank IC x 100 | 0.04 | -0.10 |
| IC t-stat | 0.38 | -0.90 |
| P&L t-stat, gross, unsmoothed | 2.81 | 2.35 |
| Sharpe, gross, best-net half-life | 0.91 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 | 0.56 |
| best-net half-life | 0 | 0 |
| style R² | 0.42 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.86** | 0.09 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.91 | 0.86 | 0.09 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.03 | 0.29 | -0.02 | 0.03 | 0.18 | 0.12 | 0.02 | 0.21 | -0.15 | -0.33 | -0.34 | -0.48 | -0.39 | 0.28 | 0.42 | 1.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.63 | 0.91 | 1.42% | 0.39% | 3.1% |
| 2 | 0.61 | 0.86 | 1.39% | 0.31% | 2.4% |
| 5 | 0.60 | 0.83 | 1.36% | 0.28% | 2.2% |
| 10 | 0.58 | 0.81 | 1.32% | 0.27% | 2.1% |
| 20 | 0.59 | 0.81 | 1.32% | 0.26% | 2.1% |
| 40 | 0.61 | 0.83 | 1.36% | 0.26% | 2.1% |
| 60 | 0.62 | 0.84 | 1.39% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.03 | 0.03 | 0.02 | 0.02 | 0.02 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.00 | 0.00 | -0.00 | -0.00 | 0.00 | -0.00 | -0.00 | -0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.45 | -0.72 | -1.10 | -0.72 | -1.10 | -0.72 | -1.10 |
| 2013 | -0.18 | 1.06 | 0.63 | 1.06 | 0.63 | 1.06 | 0.63 |
| 2014 | 0.59 | 2.52 | 2.19 | 2.52 | 2.19 | 2.52 | 2.19 |
| 2015 | 0.10 | 1.31 | 1.00 | 1.31 | 1.00 | 1.31 | 1.00 |
| 2016 | -0.21 | -0.68 | -0.93 | -0.68 | -0.93 | -0.68 | -0.93 |
| 2017 | -0.01 | 1.30 | 1.04 | 1.30 | 1.04 | 1.30 | 1.04 |
| 2018 | 0.53 | 2.43 | 2.13 | 2.43 | 2.13 | 2.43 | 2.13 |
| 2019 | -0.19 | 0.30 | -0.03 | 0.30 | -0.03 | 0.30 | -0.03 |
| 2020 | 0.30 | 1.84 | 1.62 | 1.84 | 1.62 | 1.84 | 1.62 |
| 2021 | -0.13 | -0.20 | -0.46 | -0.20 | -0.46 | -0.20 | -0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: 107% of the gross P&L (13% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.94% against 2.06%).
- Against the market: long side 1.90% a year (Sharpe 0.77), short side 0.16% (Sharpe 0.12; positive = its names lagged the market); long share 92%. Raw: long 9.78%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.47% | 0.32 | 0.35 |
| mid | 29% | 0.60% | 0.57 | 0.32 |
| high | 48% | 0.99% | 1.25 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.073% | 3.5% | 2327 |
| ALNY@2004-05-28 | ALNY | 0.065% | 3.1% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.054% | 2.6% | 985 |
| UBNT@2011-10-14 | UI | -0.053% | -2.6% | 2307 |
| ITCI@2014-01-31 | ITCI | 0.053% | 2.6% | 1595 |
| ENPH@2012-03-30 | ENPH | -0.049% | -2.4% | 989 |
| MU@2004-01-02 | MU | 0.048% | 2.3% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.048% | 2.3% | 2517 |
| GNRC@2010-02-11 | GNRC | -0.042% | -2.1% | 2517 |
| ALGN@2004-01-02 | ALGN | -0.041% | -2.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00120 | 281.1% | -0.3370% | -1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 230.9% | 0.2774% | 1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00125 | 193.5% | 0.2417% | 1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00141 | 170.8% | 0.2411% | 1.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00162 | 140.1% | -0.2276% | -1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00111 | 199.7% | 0.2221% | 1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00150 | 145.0% | -0.2181% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00124 | 171.6% | 0.2135% | 1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00109 | 172.2% | 0.1885% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00109 | 168.1% | 0.1838% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | 0.16 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **49,324**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
