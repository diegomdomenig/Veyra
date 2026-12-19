# r2_fc63_asset_growth_by_funding__z

The main with a winsorised z-score instead of rank.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.24 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.31 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -585% / 19% / -113% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.46 |
| IC t-stat (Newey-West, 10 lags) | 5.01 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 4.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.42 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 4.6% |
| cost-model cost a year | 2.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.01% / 0.47% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.14 | 0.09 |
| residual Sharpe after momentum and reversal | 0.24 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.22 |
| rank IC x 100 | 0.31 | 0.47 |
| IC t-stat | 5.01 | 4.88 |
| P&L t-stat, gross, unsmoothed | 0.42 | 0.26 |
| Sharpe, gross, best-net half-life | 0.14 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.04 |
| best-net half-life | 0 | 0 |
| style R² | 0.37 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.14 | **0.24** | -0.11 | -0.05 | 0.02 |
| unsmoothed (h0) | 0.14 | 0.24 | -0.11 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.15 | -0.41 | 0.08 | 0.04 | -0.30 | -0.18 | 0.05 | -0.18 | 0.21 | 0.12 | 0.15 | 0.50 | 0.19 | -0.16 | 0.37 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.14 | -0.32% | 0.58% | 4.6% |
| 2 | -0.13 | 0.08 | -0.45% | 0.47% | 3.7% |
| 5 | -0.14 | 0.05 | -0.49% | 0.43% | 3.4% |
| 10 | -0.15 | 0.03 | -0.53% | 0.40% | 3.2% |
| 20 | -0.16 | 0.02 | -0.56% | 0.38% | 3.0% |
| 40 | -0.14 | 0.04 | -0.46% | 0.35% | 2.8% |
| 60 | -0.11 | 0.07 | -0.35% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.30 | 0.28 | 0.28 | 0.28 | 0.28 | 0.28 | 0.29 | 0.29 | 0.28 | 0.28 | 0.28 | 0.28 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | -0.39 | -0.81 | -0.39 | -0.81 | -0.39 | -0.81 |
| 2013 | -0.06 | 0.14 | -0.15 | 0.14 | -0.15 | 0.14 | -0.15 |
| 2014 | 0.33 | -0.24 | -0.43 | -0.24 | -0.43 | -0.24 | -0.43 |
| 2015 | 0.31 | 0.85 | 0.63 | 0.85 | 0.63 | 0.85 | 0.63 |
| 2016 | 0.42 | 1.25 | 1.00 | 1.25 | 1.00 | 1.25 | 1.00 |
| 2017 | 0.46 | -0.44 | -0.69 | -0.44 | -0.69 | -0.44 | -0.69 |
| 2018 | 0.48 | 0.68 | 0.44 | 0.68 | 0.44 | 0.68 | 0.44 |
| 2019 | 0.06 | -1.72 | -2.01 | -1.72 | -2.01 | -1.72 | -2.01 |
| 2020 | 0.42 | -1.11 | -1.30 | -1.11 | -1.30 | -1.11 | -1.30 |
| 2021 | 0.69 | 1.79 | 1.60 | 1.79 | 1.60 | 1.79 | 1.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.14

- Top 1% of name-days: -585% of the gross P&L (19% of the absolute contributions); top 10 names: -113%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.04% against 0.51%).
- Against the market: long side 0.01% a year (Sharpe 0.00), short side 0.47% (Sharpe 0.10; positive = its names lagged the market); long share 2%. Raw: long 7.89%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 253% | 1.28% | 0.70 | 0.30 |
| mid | -135% | -0.68% | -0.29 | 0.37 |
| high | -18% | -0.09% | -0.06 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | -0.172% | -34.1% | 1287 |
| TSLA@2010-06-29 | TSLA | -0.142% | -28.0% | 2238 |
| ICPT@2012-10-11 | ICPT | -0.140% | -27.7% | 1269 |
| RCAP@2013-06-05 | RCAP | 0.117% | 23.2% | 238 |
| ALNY@2004-05-28 | ALNY | -0.114% | -22.5% | 1506 |
| HTI@2004-11-01 | HALO | -0.113% | -22.3% | 1538 |
| ADPT@2014-06-25 | ADPT | -0.108% | -21.3% | 420 |
| SOLR@2008-07-24 |  | 0.102% | 20.2% | 164 |
| NBIX@2004-01-02 | NBIX | -0.099% | -19.5% | 1805 |
| WFR@2004-01-02 | SUNE | 0.098% | 19.3% | 534 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00536 | 281.1% | -1.5054% | -29.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00457 | 295.4% | -1.3492% | -26.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00461 | 171.6% | -0.7903% | -15.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00411 | 130.0% | -0.5346% | -10.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00539 | -92.8% | 0.4997% | 9.9% | yes |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00503 | 86.9% | -0.4367% | -8.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00452 | 85.8% | -0.3882% | -7.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00440 | 87.3% | -0.3838% | -7.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00481 | 76.3% | -0.3674% | -7.3% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00507 | 72.0% | -0.3649% | -7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.33 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **87,341**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
