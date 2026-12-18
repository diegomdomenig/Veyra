# r2_fq2_cbop_true__noacq

The main score among firms without acquisitions in the year (names outside at 0).

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -103% / 13% / 19% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 2.18 |
| IC t-stat (Newey-West, 10 lags) | 6.75 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0065 / 6.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.13 |
| residual Sharpe after momentum and reversal | 0.53 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.29 |
| rank IC x 100 | 0.51 | 0.68 |
| IC t-stat | 6.75 | 5.60 |
| P&L t-stat, gross, unsmoothed | 1.57 | 0.36 |
| Sharpe, gross, best-net half-life | 0.55 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | -0.03 |
| best-net half-life | 0 | 0 |
| style R² | 0.30 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.53** | 0.05 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.55 | 0.53 | 0.05 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.13 | -0.32 | 0.11 | 0.03 | -0.18 | 0.06 | 0.03 | 0.02 | 0.17 | 0.04 | -0.04 | 0.43 | -0.00 | -0.02 | 0.30 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.24 | 0.55 | 0.53% | 0.41% | 3.3% |
| 2 | 0.20 | 0.48 | 0.43% | 0.35% | 2.8% |
| 5 | 0.15 | 0.42 | 0.32% | 0.33% | 2.6% |
| 10 | 0.12 | 0.38 | 0.25% | 0.32% | 2.5% |
| 20 | 0.11 | 0.37 | 0.23% | 0.30% | 2.4% |
| 40 | 0.16 | 0.42 | 0.32% | 0.29% | 2.3% |
| 60 | 0.21 | 0.47 | 0.43% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.50 | 0.48 | 0.47 | 0.46 | 0.46 | 0.46 | 0.46 | 0.46 | 0.46 | 0.45 | 0.45 | 0.45 | 0.45 | 0.46 | 0.46 | 0.47 | 0.46 | 0.46 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | -0.42 | -0.76 | -0.42 | -0.76 | -0.42 | -0.76 |
| 2013 | -0.10 | -1.08 | -1.45 | -1.08 | -1.45 | -1.08 | -1.45 |
| 2014 | 0.63 | 0.45 | 0.11 | 0.45 | 0.11 | 0.45 | 0.11 |
| 2015 | 0.55 | 2.17 | 1.80 | 2.17 | 1.80 | 2.17 | 1.80 |
| 2016 | 0.29 | 0.91 | 0.54 | 0.91 | 0.54 | 0.91 | 0.54 |
| 2017 | 0.62 | -0.31 | -0.68 | -0.31 | -0.68 | -0.31 | -0.68 |
| 2018 | 0.91 | 2.11 | 1.77 | 2.11 | 1.77 | 2.11 | 1.77 |
| 2019 | 0.29 | -1.11 | -1.46 | -1.11 | -1.46 | -1.11 | -1.46 |
| 2020 | 0.27 | -0.40 | -0.65 | -0.40 | -0.65 | -0.40 | -0.65 |
| 2021 | 1.43 | 2.38 | 2.16 | 2.38 | 2.16 | 2.38 | 2.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: -103% of the gross P&L (13% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.58% against 1.20%).
- Against the market: long side 0.78% a year (Sharpe 0.40), short side 0.39% (Sharpe 0.16; positive = its names lagged the market); long share 67%. Raw: long 8.65%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.55% | 0.45 | 0.34 |
| mid | 44% | 0.52% | 0.42 | 0.34 |
| high | 10% | 0.12% | 0.11 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.085% | -7.1% | 2517 |
| GME@2004-01-02 | GME | -0.083% | -6.9% | 1249 |
| MED@2004-01-02 | MED | 0.080% | 6.7% | 2465 |
| SGMS@2004-01-02 | SGMS | 0.067% | 5.6% | 1222 |
| NTLA@2016-05-06 | NTLA | 0.063% | 5.3% | 1048 |
| UBNT@2011-10-14 | UI | 0.062% | 5.1% | 2300 |
| USNA@2004-01-02 | USNA | 0.060% | 5.0% | 2466 |
| MANH@2004-01-02 | MANH | 0.060% | 5.0% | 2424 |
| ACAD@2004-05-27 | ACAD | -0.059% | -4.9% | 2245 |
| STMP@2004-01-02 |  | 0.059% | 4.9% | 2133 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00294 | 130.4% | 0.3837% | 3.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00219 | 168.1% | -0.3689% | -3.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00123 | 295.4% | -0.3648% | -3.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00166 | 199.7% | 0.3322% | 2.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00305 | 99.8% | 0.3047% | 2.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00154 | 171.6% | -0.2643% | -2.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00267 | 97.6% | -0.2605% | -2.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00144 | 170.8% | -0.2463% | -2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00162 | 151.2% | -0.2446% | -2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00118 | 193.5% | -0.2280% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.60 | 0.42 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **54,350**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
