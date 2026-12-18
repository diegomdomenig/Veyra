# r2_fc3_fund_breadth__tenq_mag

Magnitude composite of the five 10-Q lines: mean of the centred ranks of their changes (at least 3).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.77 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -62% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0064 |
| IC information ratio, annualised | 2.51 |
| IC t-stat (Newey-West, 10 lags) | 7.40 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0064 / 7.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 0.96% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.62% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.83 | 0.70 |
| residual Sharpe after momentum and reversal | 0.77 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.72 |
| rank IC x 100 | 0.64 | 0.63 |
| IC t-stat | 7.40 | 6.86 |
| P&L t-stat, gross, unsmoothed | 2.56 | 2.15 |
| Sharpe, gross, best-net half-life | 0.80 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.83 | **0.77** | 0.24 | -0.01 | 0.36 |
| unsmoothed (h0) | 0.83 | 0.77 | 0.24 | -0.01 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.18 | 0.04 | 0.01 | -0.00 | -0.05 | 0.53 | -0.05 | 0.14 | 0.16 | -0.26 | -0.27 | -0.09 | -0.16 | 0.41 | 0.45 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 0.83 | 0.64% | 0.57% | 4.5% |
| 2 | 0.21 | 0.62 | 0.39% | 0.48% | 3.8% |
| 5 | 0.19 | 0.57 | 0.35% | 0.45% | 3.5% |
| 10 | 0.23 | 0.59 | 0.44% | 0.42% | 3.3% |
| 20 | 0.35 | 0.69 | 0.66% | 0.39% | 3.1% |
| 40 | 0.46 | 0.77 | 0.89% | 0.34% | 2.7% |
| 60 | 0.50 | 0.80 | 0.96% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.64 | 0.57 | 0.54 | 0.53 | 0.53 | 0.51 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.49 | 0.51 | 0.50 | 0.50 | 0.49 | 0.50 | 0.50 | 0.48 | 0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.84 | 2.45 | 1.81 | 2.45 | 1.81 | 2.14 | 1.72 |
| 2013 | 0.44 | 0.74 | -0.02 | 0.74 | -0.02 | 0.33 | -0.13 |
| 2014 | 0.73 | 1.58 | 0.89 | 1.58 | 0.89 | 1.59 | 1.15 |
| 2015 | 0.91 | 1.00 | 0.48 | 1.00 | 0.48 | 1.32 | 0.98 |
| 2016 | 0.45 | -0.40 | -0.90 | -0.40 | -0.90 | -0.57 | -0.88 |
| 2017 | 1.29 | 2.82 | 2.33 | 2.82 | 2.33 | 2.14 | 1.86 |
| 2018 | 0.96 | 2.09 | 1.55 | 2.09 | 1.55 | 1.84 | 1.52 |
| 2019 | -0.16 | -0.28 | -0.89 | -0.28 | -0.89 | -1.30 | -1.68 |
| 2020 | 0.06 | -1.04 | -1.32 | -1.04 | -1.32 | -0.65 | -0.85 |
| 2021 | 0.89 | 2.24 | 1.81 | 2.24 | 1.81 | 2.46 | 2.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.83

- Top 1% of name-days: -62% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.49% against 1.47%).
- Against the market: long side 1.02% a year (Sharpe 0.79), short side 0.43% (Sharpe 0.42; positive = its names lagged the market); long share 70%. Raw: long 8.89%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.28% | 0.32 | 0.33 |
| mid | 49% | 0.71% | 0.83 | 0.33 |
| high | 32% | 0.48% | 0.55 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.071% | -4.9% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.050% | 3.4% | 985 |
| NFLX@2004-01-02 | NFLX | -0.037% | -2.5% | 2517 |
| REGN@2004-01-02 | REGN | -0.037% | -2.5% | 2517 |
| IMGN@2004-01-02 | IMGN | 0.036% | 2.5% | 1340 |
| WLL@2004-01-02 | WLL | 0.033% | 2.2% | 1985 |
| NVCR@2015-10-02 | NVCR | 0.033% | 2.2% | 1113 |
| TRIP@2011-12-21 | TRIP | -0.032% | -2.2% | 2234 |
| ADPT@2014-06-25 | ADPT | 0.031% | 2.1% | 420 |
| TUP@2004-01-02 | TUP | 0.030% | 2.1% | 2368 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00135 | 172.2% | 0.2321% | 1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00149 | 134.8% | -0.2008% | -1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00173 | 103.9% | -0.1798% | -1.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00150 | -92.8% | 0.1388% | 0.9% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00106 | 130.0% | 0.1378% | 0.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00148 | 92.7% | -0.1371% | -0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00087 | 151.2% | 0.1309% | 0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00109 | 120.1% | 0.1306% | 0.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00120 | 103.9% | -0.1246% | -0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00137 | 85.8% | -0.1175% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.71 | 0.68 |

## Trials

Trials in this window, every evaluation counted: **22,136**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
