# r2_fc63_asset_growth_by_funding__xext

-ext residualised each session (OLS) on dA and ret over growers: external funding at equal growth and retained earnings; state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.16 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.44 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -102% / 13% / -52% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 4.12 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 4.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / -0.23% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.28 | 0.21 |
| residual Sharpe after momentum and reversal | 0.16 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.33 |
| rank IC x 100 | 0.26 | 0.24 |
| IC t-stat | 4.12 | 3.62 |
| P&L t-stat, gross, unsmoothed | 0.90 | 0.69 |
| Sharpe, gross, best-net half-life | 0.28 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.12 |
| best-net half-life | 0 | 0 |
| style R² | 0.31 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.28 | **0.16** | 0.20 | -0.02 | 0.21 |
| unsmoothed (h0) | 0.28 | 0.16 | 0.20 | -0.02 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.10 | 0.24 | -0.01 | -0.04 | 0.10 | 0.41 | 0.03 | 0.25 | -0.03 | -0.27 | -0.33 | -0.23 | -0.37 | 0.24 | 0.31 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.28 | -0.23% | 0.56% | 4.4% |
| 2 | -0.15 | 0.20 | -0.30% | 0.45% | 3.6% |
| 5 | -0.18 | 0.14 | -0.37% | 0.41% | 3.3% |
| 10 | -0.21 | 0.10 | -0.42% | 0.38% | 3.0% |
| 20 | -0.26 | 0.03 | -0.53% | 0.35% | 2.8% |
| 40 | -0.32 | -0.04 | -0.64% | 0.32% | 2.6% |
| 60 | -0.33 | -0.04 | -0.65% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.26 | 0.24 | 0.25 | 0.22 | 0.22 | 0.21 | 0.21 | 0.20 | 0.20 | 0.18 | 0.19 | 0.19 | 0.20 | 0.19 | 0.19 | 0.18 | 0.18 | 0.19 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | -0.72 | -1.30 | -0.72 | -1.30 | -0.72 | -1.30 |
| 2013 | -0.18 | -1.99 | -2.60 | -1.99 | -2.60 | -1.99 | -2.60 |
| 2014 | 0.35 | 1.06 | 0.64 | 1.06 | 0.64 | 1.06 | 0.64 |
| 2015 | 0.66 | 1.03 | 0.66 | 1.03 | 0.66 | 1.03 | 0.66 |
| 2016 | -0.05 | -1.38 | -1.77 | -1.38 | -1.77 | -1.38 | -1.77 |
| 2017 | 0.42 | 1.32 | 0.77 | 1.32 | 0.77 | 1.32 | 0.77 |
| 2018 | 0.52 | 1.31 | 0.88 | 1.31 | 0.88 | 1.31 | 0.88 |
| 2019 | 0.00 | -0.53 | -0.88 | -0.53 | -0.88 | -0.53 | -0.88 |
| 2020 | 0.37 | 1.67 | 1.39 | 1.67 | 1.39 | 1.67 | 1.39 |
| 2021 | 0.34 | -0.19 | -0.58 | -0.19 | -0.58 | -0.19 | -0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.28

- Top 1% of name-days: -102% of the gross P&L (13% of the absolute contributions); top 10 names: -52%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.85% against 0.57%).
- Against the market: long side 0.81% a year (Sharpe 0.27), short side -0.23% (Sharpe -0.11; positive = its names lagged the market); long share 139%. Raw: long 8.67%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.06% | -0.06 | 0.29 |
| mid | 23% | 0.13% | 0.10 | 0.36 |
| high | 87% | 0.50% | 0.46 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | -0.096% | -16.8% | 1287 |
| ARWR@2004-09-03 | ARWR | -0.079% | -13.7% | 1009 |
| ICPT@2012-10-11 | ICPT | -0.074% | -12.9% | 1269 |
| ROKU@2017-09-28 | ROKU | 0.067% | 11.7% | 789 |
| IMMU@2004-01-02 |  | 0.067% | 11.6% | 668 |
| ALGN@2004-01-02 | ALGN | 0.066% | 11.5% | 2373 |
| CVNA@2017-04-28 | CVNA | -0.064% | -11.1% | 855 |
| NVAX@2004-01-02 | NVAX | -0.064% | -11.1% | 935 |
| AXSM@2015-11-19 | AXSM | -0.062% | -10.8% | 455 |
| PTLA@2013-05-22 |  | -0.059% | -10.2% | 815 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00274 | 295.4% | -0.8086% | -14.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00281 | 281.1% | -0.7899% | -13.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00234 | 171.6% | -0.4023% | -7.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00262 | 99.8% | 0.2611% | 4.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00173 | 145.0% | 0.2511% | 4.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00246 | 101.1% | 0.2489% | 4.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00281 | 85.8% | -0.2408% | -4.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00246 | -92.8% | 0.2278% | 4.0% | yes |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00259 | 86.9% | -0.2247% | -3.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00317 | 70.5% | -0.2233% | -3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.30 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **88,440**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
