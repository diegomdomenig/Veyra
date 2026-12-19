# r2_an33_pt_rev_net_of_price__chg

As main on changed targets only (dT != 0): an unchanged target makes e = -gapP, a pure price-reversal bet.

Family AN, catalogue idea AN33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.90 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.91 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 105% / 34% / 44% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.97 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 2.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.61 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.59 |
| Sharpe, net, traded one session later | 0.66 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 2.19% |
| daily turnover | 5.1% |
| cost-model cost a year | 2.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.22% / 1.84% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 1.04 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.84 | 1.03 |
| residual Sharpe after momentum and reversal | 0.90 | 1.13 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 1.08 |
| rank IC x 100 | 0.09 | 0.14 |
| IC t-stat | 1.97 | 2.49 |
| P&L t-stat, gross, unsmoothed | 2.61 | 3.22 |
| Sharpe, gross, best-net half-life | 0.86 | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | 0.85 |
| best-net half-life | 20 | 20 |
| style R² | 0.05 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.87 | **0.90** | -0.12 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.84 | 0.82 | -0.10 | 0.09 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.12 | 0.00 | 0.00 | 0.02 | 0.01 | -0.16 | -0.06 | -0.08 | -0.10 | 0.03 | 0.11 | 0.07 | 0.07 | -0.03 | 0.05 | 0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.40 | 0.84 | 1.80% | 1.72% | 13.7% |
| 2 | 0.52 | 0.86 | 2.23% | 1.19% | 9.4% |
| 5 | 0.53 | 0.83 | 2.16% | 0.96% | 7.6% |
| 10 | 0.59 | 0.87 | 2.23% | 0.79% | 6.3% |
| 20 | 0.61 | 0.86 | 2.19% | 0.64% | 5.1% |
| 40 | 0.49 | 0.74 | 1.48% | 0.51% | 4.1% |
| 60 | 0.40 | 0.65 | 1.15% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.09 | 0.10 | 0.08 | 0.06 | 0.08 | 0.07 | 0.07 | 0.07 | 0.06 | 0.05 | 0.06 | 0.05 | 0.06 | 0.09 | 0.08 | 0.09 | 0.09 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.48 | 0.23 | -0.20 | -0.58 | 0.50 | 0.26 |
| 2013 | 0.14 | -0.89 | -1.40 | 0.06 | -0.75 | -0.90 | -1.35 |
| 2014 | 0.10 | 1.20 | 0.95 | 1.94 | 1.52 | 1.12 | 0.90 |
| 2015 | 0.27 | 1.35 | 1.06 | 2.30 | 1.86 | 0.66 | 0.38 |
| 2016 | -0.05 | -0.03 | -0.30 | -0.14 | -0.54 | -0.13 | -0.37 |
| 2017 | 0.16 | 1.37 | 1.20 | 0.87 | 0.60 | 1.80 | 1.63 |
| 2018 | -0.02 | 2.46 | 2.21 | 0.68 | 0.17 | 2.67 | 2.47 |
| 2019 | 0.20 | 0.57 | 0.17 | 0.77 | 0.12 | 0.60 | 0.24 |
| 2020 | -0.09 | 0.14 | -0.26 | 1.81 | 1.20 | -0.39 | -0.73 |
| 2021 | 0.04 | 0.94 | 0.55 | 1.03 | 0.41 | 0.84 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.87

- Top 1% of name-days: 105% of the gross P&L (34% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 3.26% against 3.27%).
- Against the market: long side 1.57% a year (Sharpe 0.46), short side 1.69% (Sharpe 0.47; positive = its names lagged the market); long share 48%. Raw: long 9.29%, short -6.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.83% | 0.38 | 0.16 |
| mid | 24% | 0.78% | 0.30 | 0.31 |
| high | 51% | 1.66% | 0.65 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.411% | 12.6% | 283 |
| NKTR@2004-01-02 | NKTR | 0.396% | 12.1% | 2151 |
| FOSL@2004-01-02 | FOSL | 0.284% | 8.7% | 1981 |
| TGTX@2013-05-30 | TGTX | 0.269% | 8.2% | 1013 |
| NCMI@2007-02-08 | NCMI | 0.268% | 8.2% | 975 |
| OMER@2009-10-08 | OMER | -0.246% | -7.5% | 397 |
| CWEI@2004-01-02 |  | 0.189% | 5.8% | 883 |
| SPWRA@2008-09-30 | SPWR | -0.153% | -4.7% | 1742 |
| NMBL@2013-12-13 |  | 0.137% | 4.2% | 470 |
| WDC@2004-01-02 | WDC | -0.133% | -4.1% | 2329 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.02315 | -92.8% | 2.1474% | 6.6% | yes |
| 2017-05-05 | NCMI@2007-02-08 | NCMI | -0.06472 | -26.1% | 1.6870% | 5.2% |  |
| 2017-10-27 | LJPC@2004-01-02 | LJPC | -0.20003 | 7.4% | -1.4847% | -4.5% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | -0.02659 | 55.4% | -1.4721% | -4.5% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.02537 | 50.0% | -1.2695% | -3.9% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.02297 | 51.2% | -1.1772% | -3.6% |  |
| 2017-10-03 | ZYNE@2015-08-05 | ZYNE | 0.09215 | 12.5% | 1.1559% | 3.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.01232 | 87.7% | 1.0811% | 3.3% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.02075 | -51.9% | 1.0761% | 3.3% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01941 | -55.0% | 1.0676% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.84

- Top 1% of name-days: 82% of the gross P&L (24% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 3.74% against 3.77%).
- Against the market: long side 2.44% a year (Sharpe 0.62), short side 1.31% (Sharpe 0.33; positive = its names lagged the market); long share 65%. Raw: long 10.12%, short -6.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.50% | 0.21 | 0.15 |
| mid | 26% | 0.98% | 0.31 | 0.30 |
| high | 61% | 2.29% | 0.79 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMER@2009-10-08 | OMER | -0.425% | -11.3% | 222 |
| NKTR@2004-01-02 | NKTR | 0.388% | 10.3% | 657 |
| VRTX@2004-01-02 | VRTX | -0.307% | -8.1% | 949 |
| SOLR@2008-07-24 |  | 0.306% | 8.1% | 155 |
| NCMI@2007-02-08 | NCMI | 0.304% | 8.1% | 179 |
| AERI@2013-10-25 | AERI | -0.237% | -6.3% | 425 |
| ZONA@2004-01-02 | RPRX | 0.230% | 6.1% | 104 |
| FOSL@2004-01-02 | FOSL | 0.226% | 6.0% | 232 |
| BKHM@2004-09-20 | OCLR | -0.201% | -5.3% | 42 |
| NMBL@2013-12-13 | NMBL | 0.172% | 4.6% | 126 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-02 | BKHM@2004-09-20 | OCLR | 0.10811 | -25.7% | -2.7770% | -7.4% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | -0.04928 | 55.4% | -2.7283% | -7.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.02132 | -92.8% | 1.9773% | 5.3% | yes |
| 2017-05-05 | NCMI@2007-02-08 | NCMI | -0.07228 | -26.1% | 1.8840% | 5.0% |  |
| 2017-06-13 | OMER@2009-10-08 | OMER | -0.12586 | 14.5% | -1.8253% | -4.8% |  |
| 2017-11-10 | FOSL@2004-01-02 | FOSL | 0.09668 | 16.2% | 1.5660% | 4.2% |  |
| 2017-06-14 | OMER@2009-10-08 | OMER | -0.12761 | 12.2% | -1.5576% | -4.1% |  |
| 2017-06-27 | OMER@2009-10-08 | OMER | -0.15657 | -9.4% | 1.4652% | 3.9% |  |
| 2017-06-12 | OMER@2009-10-08 | OMER | -0.12229 | 11.8% | -1.4476% | -3.8% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.03140 | 44.9% | 1.4093% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.10 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **91,793**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
