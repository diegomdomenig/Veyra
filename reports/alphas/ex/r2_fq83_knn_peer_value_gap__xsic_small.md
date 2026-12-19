# r2_fq83_knn_peer_value_gap__xsic_small

__xsic outside the 1,000 largest names only: do the kNN peers add over the industry median where the gap earns?.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.11 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.20 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 12% / -1% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.35 |
| IC t-stat (Newey-West, 10 lags) | -1.13 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.70 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.42% / -1.08% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.21 | 0.25 |
| residual Sharpe after momentum and reversal | 0.11 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.18 |
| rank IC x 100 | -0.06 | -0.14 |
| IC t-stat | -1.13 | -2.44 |
| P&L t-stat, gross, unsmoothed | 0.70 | 0.80 |
| Sharpe, gross, best-net half-life | 0.14 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.07 |
| best-net half-life | 40 | 10 |
| style R² | 0.12 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.21 | **0.11** | -0.04 | 0.12 | 0.03 |
| unsmoothed (h0) | 0.21 | 0.11 | -0.04 | 0.12 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.10 | 0.09 | 0.09 | -0.07 | 0.13 | -0.12 | -0.09 | 0.06 | -0.04 | -0.06 | 0.06 | -0.06 | 0.01 | 0.17 | 0.12 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.21 | -0.99% | 1.32% | 10.5% |
| 2 | -0.21 | 0.13 | -0.57% | 0.67% | 5.3% |
| 5 | -0.15 | 0.14 | -0.39% | 0.51% | 4.0% |
| 10 | -0.12 | 0.14 | -0.32% | 0.42% | 3.4% |
| 20 | -0.09 | 0.14 | -0.24% | 0.37% | 2.9% |
| 40 | -0.09 | 0.14 | -0.23% | 0.33% | 2.6% |
| 60 | -0.10 | 0.12 | -0.26% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.08 | -0.08 | -0.07 | -0.09 | -0.10 | -0.11 | -0.09 | -0.10 | -0.13 | -0.12 | -0.13 | -0.13 | -0.14 | -0.12 | -0.12 | -0.12 | -0.13 | -0.12 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.97 | 0.26 | 0.97 | 0.26 | 1.65 | 1.37 |
| 2013 | -0.09 | -0.65 | -1.56 | -0.65 | -1.56 | -0.35 | -0.67 |
| 2014 | 0.08 | 0.24 | -0.38 | 0.24 | -0.38 | 0.06 | -0.17 |
| 2015 | -0.33 | -1.15 | -1.74 | -1.15 | -1.74 | -1.00 | -1.23 |
| 2016 | 0.11 | 0.92 | 0.26 | 0.92 | 0.26 | 0.45 | 0.20 |
| 2017 | -0.01 | 0.98 | 0.29 | 0.98 | 0.29 | 0.92 | 0.67 |
| 2018 | -0.45 | -0.60 | -1.23 | -0.60 | -1.23 | -0.15 | -0.40 |
| 2019 | -0.33 | -1.44 | -2.04 | -1.44 | -2.04 | -1.27 | -1.52 |
| 2020 | 0.12 | 1.50 | 1.11 | 1.50 | 1.11 | 0.88 | 0.70 |
| 2021 | 0.13 | 0.29 | -0.20 | 0.29 | -0.20 | -0.10 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.21

- Top 1% of name-days: 66% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.53% against 0.58%).
- Against the market: long side 1.65% a year (Sharpe 0.58), short side -1.07% (Sharpe -0.38; positive = its names lagged the market); long share 288%. Raw: long 9.53%, short -8.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -74% | -0.43% | -0.20 | 0.65 |
| mid | 150% | 0.87% | 0.50 | 0.32 |
| high | 24% | 0.14% | 0.22 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.264% | -45.8% | 541 |
| FLGT@2016-09-29 | FLGT | 0.162% | 28.0% | 421 |
| ITMN@2004-01-02 | ITMN | 0.156% | 27.0% | 480 |
| KLIC@2004-01-02 | KLIC | 0.104% | 18.0% | 2507 |
| SFIX@2017-11-17 | SFIX | -0.087% | -15.0% | 512 |
| RTRX@2014-01-10 | TVTX | 0.086% | 14.9% | 1390 |
| OMI@2004-01-02 | OMI | -0.084% | -14.6% | 1935 |
| ASTM@2004-01-02 | VCEL | 0.083% | 14.4% | 839 |
| PRFT@2004-01-02 | PRFT | -0.082% | -14.2% | 599 |
| MWIV@2005-08-03 |  | -0.078% | -13.4% | 792 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00659 | 170.8% | 1.1250% | 19.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00707 | 151.2% | -1.0691% | -18.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00476 | 130.0% | 0.6192% | 10.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00690 | 85.3% | 0.5888% | 10.2% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.01214 | 38.4% | -0.4668% | -8.1% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00505 | 81.4% | -0.4111% | -7.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00549 | 68.6% | -0.3768% | -6.5% |  |
| 2015-12-09 | VRA@2010-10-21 | VRA | -0.00776 | 46.1% | -0.3580% | -6.2% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | -0.00742 | 47.3% | -0.3507% | -6.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00357 | 97.6% | 0.3490% | 6.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.03 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **81,559**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
