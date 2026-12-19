# r2_an33_pt_rev_net_of_price__rac

As main plus route (a) items whose headline old target matches the broker's previous target (within 2%), so that gapP dates it (more 2012 items).

Family AN, catalogue idea AN33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.84 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.90 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 94% / 30% / 85% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.25 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.59 |
| Sharpe, net, traded one session later | 0.58 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 2.47% |
| daily turnover | 5.1% |
| cost-model cost a year | 2.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.99% / 1.35% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.95 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.78 | 0.95 |
| residual Sharpe after momentum and reversal | 0.84 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.99 |
| rank IC x 100 | 0.06 | 0.13 |
| IC t-stat | 1.25 | 2.33 |
| P&L t-stat, gross, unsmoothed | 2.32 | 2.83 |
| Sharpe, gross, best-net half-life | 0.81 | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 | 0.79 |
| best-net half-life | 20 | 20 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.81 | **0.84** | -0.13 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.78 | 0.77 | -0.10 | 0.08 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.10 | 0.01 | -0.00 | 0.01 | -0.00 | -0.13 | -0.05 | -0.07 | -0.08 | 0.02 | 0.09 | 0.05 | 0.05 | -0.03 | 0.03 | 0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.33 | 0.78 | 1.37% | 1.67% | 13.3% |
| 2 | 0.44 | 0.73 | 2.10% | 1.17% | 9.3% |
| 5 | 0.49 | 0.75 | 2.20% | 0.95% | 7.5% |
| 10 | 0.54 | 0.78 | 2.32% | 0.79% | 6.3% |
| 20 | 0.59 | 0.81 | 2.47% | 0.64% | 5.1% |
| 40 | 0.49 | 0.75 | 1.40% | 0.51% | 4.1% |
| 60 | 0.43 | 0.69 | 1.18% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.05 | 0.07 | 0.07 | 0.06 | 0.09 | 0.07 | 0.04 | 0.03 | 0.03 | 0.02 | 0.04 | 0.03 | 0.02 | 0.05 | 0.06 | 0.06 | 0.07 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.31 | 0.85 | 0.71 | -0.14 | 1.31 | 0.85 |
| 2013 | 0.24 | -1.08 | -1.56 | -0.11 | -0.96 | -1.08 | -1.56 |
| 2014 | 0.03 | 0.95 | 0.70 | 1.63 | 1.19 | 0.95 | 0.70 |
| 2015 | 0.18 | 0.06 | -0.22 | 1.48 | 1.04 | 0.06 | -0.22 |
| 2016 | -0.07 | -0.34 | -0.59 | -0.05 | -0.44 | -0.34 | -0.59 |
| 2017 | 0.01 | 1.85 | 1.74 | 0.90 | 0.63 | 1.85 | 1.74 |
| 2018 | -0.06 | 2.80 | 2.58 | 0.15 | -0.31 | 2.80 | 2.58 |
| 2019 | 0.26 | 0.20 | -0.16 | 0.58 | -0.08 | 0.20 | -0.16 |
| 2020 | -0.06 | -0.27 | -0.62 | 2.11 | 1.49 | -0.27 | -0.62 |
| 2021 | -0.03 | 0.58 | 0.23 | 0.84 | 0.23 | 0.58 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.81

- Top 1% of name-days: 94% of the gross P&L (30% of the absolute contributions); top 10 names: 85%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 3.03% against 3.36%).
- Against the market: long side 1.99% a year (Sharpe 0.47), short side 1.35% (Sharpe 0.41; positive = its names lagged the market); long share 59%. Raw: long 9.76%, short -6.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 1.24% | 0.57 | 0.18 |
| mid | 14% | 0.48% | 0.21 | 0.32 |
| high | 49% | 1.64% | 0.46 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | 1.033% | 30.8% | 2510 |
| SOLR@2008-07-24 |  | 0.339% | 10.1% | 472 |
| FOSL@2004-01-02 | FOSL | 0.339% | 10.1% | 2008 |
| NKTR@2004-01-02 | NKTR | 0.326% | 9.7% | 2252 |
| TGTX@2013-05-30 | TGTX | 0.249% | 7.4% | 1032 |
| LJPC@2004-01-02 | LJPC | -0.223% | -6.6% | 556 |
| NCMI@2007-02-08 | NCMI | 0.208% | 6.2% | 1426 |
| BAS@2005-12-09 | BAS | 0.205% | 6.1% | 1004 |
| CWEI@2004-01-02 |  | 0.193% | 5.7% | 1340 |
| BLUE@2013-06-19 | BLUE | 0.177% | 5.3% | 1698 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.17284 | 51.7% | 8.9366% | 26.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.02000 | 87.7% | 1.7547% | 5.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01767 | -92.8% | 1.6393% | 4.9% | yes |
| 2017-10-27 | LJPC@2004-01-02 | LJPC | -0.20295 | 7.4% | -1.5064% | -4.5% |  |
| 2017-09-20 | LJPC@2004-01-02 | LJPC | -0.24861 | 4.8% | -1.1903% | -3.5% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.02257 | 52.5% | -1.1849% | -3.5% |  |
| 2017-09-22 | LJPC@2004-01-02 | LJPC | -0.18250 | 5.8% | -1.0641% | -3.2% |  |
| 2017-09-18 | LJPC@2004-01-02 | LJPC | -0.24880 | 4.3% | -1.0591% | -3.2% |  |
| 2017-05-05 | NCMI@2007-02-08 | NCMI | -0.03980 | -26.1% | 1.0374% | 3.1% |  |
| 2016-02-23 | PTCT@2013-06-20 | PTCT | -0.01613 | -61.6% | 0.9944% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.78

- Top 1% of name-days: 80% of the gross P&L (23% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 3.28% against 3.28%).
- Against the market: long side 2.17% a year (Sharpe 0.58), short side 1.10% (Sharpe 0.29; positive = its names lagged the market); long share 66%. Raw: long 9.92%, short -6.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.38% | 0.16 | 0.16 |
| mid | 36% | 1.19% | 0.40 | 0.30 |
| high | 52% | 1.72% | 0.66 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMER@2009-10-08 | OMER | -0.410% | -12.5% | 222 |
| NKTR@2004-01-02 | NKTR | 0.341% | 10.4% | 729 |
| SOLR@2008-07-24 |  | 0.305% | 9.3% | 179 |
| NCMI@2007-02-08 | NCMI | 0.290% | 8.8% | 347 |
| FOSL@2004-01-02 | FOSL | 0.239% | 7.3% | 375 |
| AERI@2013-10-25 | AERI | -0.218% | -6.6% | 425 |
| ATW@2004-01-02 | ATW | -0.216% | -6.6% | 444 |
| ZONA@2004-01-02 | RPRX | 0.206% | 6.3% | 104 |
| BKHM@2004-09-20 | OCLR | -0.202% | -6.2% | 42 |
| CLVS@2011-11-16 | CLVS | 0.191% | 5.8% | 349 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-02 | BKHM@2004-09-20 | OCLR | 0.10811 | -25.7% | -2.7770% | -8.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01967 | -92.8% | 1.8241% | 5.6% | yes |
| 2017-06-13 | OMER@2009-10-08 | OMER | -0.12327 | 14.5% | -1.7877% | -5.5% |  |
| 2017-05-05 | NCMI@2007-02-08 | NCMI | -0.06805 | -26.1% | 1.7739% | 5.4% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.03313 | 52.5% | -1.7397% | -5.3% |  |
| 2017-11-10 | FOSL@2004-01-02 | FOSL | 0.09668 | 16.2% | 1.5660% | 4.8% |  |
| 2017-06-14 | OMER@2009-10-08 | OMER | -0.12487 | 12.2% | -1.5242% | -4.6% |  |
| 2017-06-27 | OMER@2009-10-08 | OMER | -0.15566 | -9.4% | 1.4568% | 4.4% |  |
| 2017-06-12 | OMER@2009-10-08 | OMER | -0.11995 | 11.8% | -1.4200% | -4.3% |  |
| 2017-06-28 | OMER@2009-10-08 | OMER | -0.14120 | -9.5% | 1.3384% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.08 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **91,807**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
