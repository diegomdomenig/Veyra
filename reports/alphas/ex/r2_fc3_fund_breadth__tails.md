# r2_fc3_fund_breadth__tails

The main score where breadth is extreme (share >= 0.8 or <= 0.2) only (names outside at 0).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.06 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.30 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -230% / 12% / 16% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.62 |
| IC t-stat (Newey-West, 10 lags) | 4.84 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0085 / 5.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / -0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.26 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.29 | 0.25 |
| residual Sharpe after momentum and reversal | 0.06 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.26 |
| rank IC x 100 | 0.35 | 0.37 |
| IC t-stat | 4.84 | 4.62 |
| P&L t-stat, gross, unsmoothed | 0.91 | 0.77 |
| Sharpe, gross, best-net half-life | 0.26 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.50 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.29 | **0.06** | 0.46 | 0.00 | 0.43 |
| unsmoothed (h0) | 0.29 | 0.06 | 0.46 | 0.00 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.17 | 0.06 | 0.04 | -0.02 | -0.01 | 0.57 | -0.04 | 0.29 | 0.16 | -0.28 | -0.28 | -0.14 | -0.15 | 0.47 | 0.50 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.29 | -0.10% | 0.78% | 6.2% |
| 2 | -0.12 | 0.16 | -0.37% | 0.63% | 5.0% |
| 5 | -0.14 | 0.13 | -0.43% | 0.57% | 4.5% |
| 10 | -0.12 | 0.14 | -0.36% | 0.52% | 4.1% |
| 20 | -0.07 | 0.17 | -0.20% | 0.45% | 3.6% |
| 40 | -0.01 | 0.23 | -0.03% | 0.38% | 3.0% |
| 60 | 0.03 | 0.26 | 0.07% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.32 | 0.30 | 0.31 | 0.32 | 0.32 | 0.31 | 0.30 | 0.31 | 0.29 | 0.28 | 0.29 | 0.29 | 0.28 | 0.28 | 0.28 | 0.26 | 0.26 | 0.26 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | 0.20 | -0.23 | 0.20 | -0.23 | 0.26 | -0.02 |
| 2013 | 0.33 | 0.84 | 0.37 | 0.84 | 0.37 | 0.52 | 0.18 |
| 2014 | 0.35 | 1.24 | 0.75 | 1.24 | 0.75 | 2.37 | 2.02 |
| 2015 | 0.74 | 1.21 | 0.89 | 1.21 | 0.89 | 0.74 | 0.50 |
| 2016 | -0.01 | -2.13 | -2.45 | -2.13 | -2.45 | -1.48 | -1.70 |
| 2017 | 0.93 | 2.72 | 2.38 | 2.72 | 2.38 | 1.89 | 1.68 |
| 2018 | -0.07 | -0.92 | -1.32 | -0.92 | -1.32 | -0.26 | -0.52 |
| 2019 | -0.01 | -0.12 | -0.45 | -0.12 | -0.45 | -1.33 | -1.60 |
| 2020 | 0.28 | -0.38 | -0.57 | -0.38 | -0.57 | -0.42 | -0.59 |
| 2021 | 0.52 | 1.60 | 1.23 | 1.60 | 1.23 | 1.52 | 1.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.29

- Top 1% of name-days: -230% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.93% against 0.93%).
- Against the market: long side 1.06% a year (Sharpe 0.43), short side -0.16% (Sharpe -0.08; positive = its names lagged the market); long share 118%. Raw: long 8.95%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.29% | 0.17 | 0.33 |
| mid | 16% | 0.15% | 0.09 | 0.33 |
| high | 53% | 0.49% | 0.30 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FTK@2005-07-27 | FTK | -0.088% | -9.5% | 732 |
| SOLR@2008-07-24 |  | 0.086% | 9.2% | 292 |
| TSLA@2010-06-29 | TSLA | 0.086% | 9.2% | 1449 |
| UAUA@2006-02-02 | UAL | -0.086% | -9.2% | 1536 |
| DOMO@2018-06-29 | DOMO | 0.078% | 8.4% | 619 |
| SPWRA@2008-09-30 | SPWR | 0.074% | 8.0% | 1107 |
| ARWR@2004-09-03 | ARWR | -0.074% | -8.0% | 962 |
| GEVA@2011-11-04 |  | -0.073% | -7.9% | 313 |
| IMGN@2004-01-02 | IMGN | 0.073% | 7.9% | 746 |
| MED@2004-01-02 | MED | 0.070% | 7.5% | 1129 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00329 | 172.2% | 0.5661% | 6.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00529 | 88.3% | 0.4671% | 5.0% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00473 | 92.8% | -0.4386% | -4.7% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00566 | 74.6% | 0.4221% | 4.5% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00582 | 69.6% | 0.4055% | 4.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00426 | -92.8% | 0.3951% | 4.3% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00340 | 112.2% | -0.3811% | -4.1% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00514 | 72.4% | -0.3723% | -4.0% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00524 | 63.2% | 0.3314% | 3.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00294 | 112.4% | -0.3309% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.33 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **59,740**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
