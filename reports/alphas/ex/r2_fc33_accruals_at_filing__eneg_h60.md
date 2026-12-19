# r2_fc33_accruals_at_filing__eneg_h60

Doubt test: __eneg (eps_sue < 0) held 60 sessions; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.57 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.55 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 82% / 19% / -19% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 2.08 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.71 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / 0.53% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.57 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.52 | 0.51 |
| residual Sharpe after momentum and reversal | 0.57 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.54 |
| rank IC x 100 | 0.09 | 0.07 |
| IC t-stat | 2.08 | 1.43 |
| P&L t-stat, gross, unsmoothed | 1.71 | 1.70 |
| Sharpe, gross, best-net half-life | 0.56 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.26 |
| best-net half-life | 40 | 60 |
| style R² | 0.04 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.56 | **0.57** | -0.02 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.52 | 0.47 | -0.01 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.06 | -0.03 | -0.03 | -0.02 | -0.00 | -0.04 | -0.01 | -0.16 | -0.01 | 0.07 | 0.09 | 0.03 | 0.06 | -0.07 | 0.04 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.52 | -0.30% | 1.19% | 9.5% |
| 2 | -0.19 | 0.31 | -0.41% | 0.82% | 6.5% |
| 5 | -0.12 | 0.31 | -0.26% | 0.66% | 5.2% |
| 10 | -0.01 | 0.38 | -0.03% | 0.56% | 4.4% |
| 20 | 0.10 | 0.47 | 0.19% | 0.48% | 3.8% |
| 40 | 0.20 | 0.56 | 0.37% | 0.41% | 3.2% |
| 60 | 0.18 | 0.53 | 0.33% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.07 | 0.07 | 0.04 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.06 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.03 | 0.03 | 0.02 | 0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 1.74 | 1.46 | 0.55 | 0.02 | 1.74 | 1.46 |
| 2013 | 0.41 | 1.82 | 1.33 | 2.46 | 1.57 | 1.82 | 1.33 |
| 2014 | 0.15 | -0.73 | -1.08 | -0.15 | -0.81 | -0.73 | -1.08 |
| 2015 | 0.09 | -0.74 | -1.17 | -0.07 | -0.88 | -0.74 | -1.17 |
| 2016 | 0.21 | 0.91 | 0.50 | 0.65 | -0.10 | 0.91 | 0.50 |
| 2017 | 0.28 | 1.62 | 1.26 | 3.14 | 2.37 | 1.62 | 1.26 |
| 2018 | 0.20 | 1.16 | 0.77 | 0.90 | 0.26 | 1.16 | 0.77 |
| 2019 | -0.04 | 0.86 | 0.47 | 0.03 | -0.77 | 0.86 | 0.47 |
| 2020 | -0.32 | -1.67 | -2.00 | -1.76 | -2.30 | -1.67 | -2.00 |
| 2021 | 0.04 | 1.17 | 0.85 | 0.96 | 0.35 | 1.17 | 0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.56

- Top 1% of name-days: 82% of the gross P&L (19% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 0.95% against 1.03%).
- Against the market: long side 0.51% a year (Sharpe 0.28), short side 0.53% (Sharpe 0.29; positive = its names lagged the market); long share 49%. Raw: long 8.38%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.02% | -0.01 | 0.32 |
| mid | 77% | 0.79% | 0.66 | 0.32 |
| high | 25% | 0.26% | 0.24 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | -0.137% | -13.2% | 109 |
| NIHD@2004-01-02 | NIHD | 0.122% | 11.8% | 420 |
| BID@2004-01-02 |  | -0.106% | -10.3% | 1972 |
| PBYI@2012-10-19 | PBYI | -0.101% | -9.8% | 1861 |
| FSLR@2006-11-17 | FSLR | 0.093% | 9.0% | 2476 |
| UPL@2004-01-02 | UPL | 0.085% | 8.2% | 985 |
| SOLR@2008-07-24 |  | -0.076% | -7.3% | 311 |
| SIG@2004-11-16 | SIG | -0.075% | -7.3% | 2099 |
| ITCI@2014-01-31 | ITCI | -0.073% | -7.0% | 1595 |
| MRTX@2013-07-15 | MRTX | 0.070% | 6.7% | 1005 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00301 | 295.4% | -0.8903% | -8.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00322 | 168.1% | 0.5412% | 5.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00309 | 172.2% | 0.5322% | 5.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00502 | 96.0% | 0.4816% | 4.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00275 | 151.2% | 0.4156% | 4.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00447 | 86.9% | -0.3881% | -3.8% |  |
| 2012-04-26 | NIHD@2004-01-02 | NIHD | -0.01631 | -23.2% | 0.3779% | 3.7% |  |
| 2012-08-02 | FSLR@2006-11-17 | FSLR | 0.01708 | 21.1% | 0.3612% | 3.5% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00349 | 92.4% | -0.3221% | -3.1% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00377 | 80.4% | 0.3027% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: 31% of the gross P&L (13% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.17% against 1.15%).
- Against the market: long side 0.90% a year (Sharpe 0.40), short side 0.25% (Sharpe 0.11; positive = its names lagged the market); long share 78%. Raw: long 8.82%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.40% | 0.30 | 0.33 |
| mid | 26% | 0.30% | 0.22 | 0.32 |
| high | 39% | 0.45% | 0.34 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | -0.217% | -19.0% | 106 |
| BID@2004-01-02 | BID | -0.171% | -14.9% | 944 |
| NVAX@2004-01-02 | NVAX | 0.138% | 12.1% | 698 |
| PBYI@2012-10-19 | PBYI | -0.116% | -10.1% | 1123 |
| ANR@2005-02-15 | ANR | 0.093% | 8.2% | 371 |
| CSC@2004-01-02 |  | 0.090% | 7.8% | 464 |
| ITCI@2014-01-31 | ITCI | -0.087% | -7.6% | 701 |
| MPET@2004-01-02 | TELL | 0.078% | 6.8% | 282 |
| SOLR@2008-07-24 |  | -0.077% | -6.7% | 240 |
| MRTX@2013-07-15 | MRTX | 0.076% | 6.7% | 862 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00377 | 295.4% | -1.1126% | -9.7% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | 0.04458 | 18.5% | 0.8267% | 7.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00276 | 172.2% | 0.4755% | 4.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00278 | 168.1% | 0.4672% | 4.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00476 | 96.0% | 0.4568% | 4.0% |  |
| 2012-08-01 | CECO@2004-01-02 | CECO | -0.02027 | -21.7% | 0.4390% | 3.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00277 | 151.2% | 0.4191% | 3.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00244 | 171.6% | -0.4190% | -3.7% |  |
| 2012-02-03 | BID@2004-01-02 | BID | -0.05112 | 7.8% | -0.4003% | -3.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00341 | 114.4% | 0.3904% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.09 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **81,741**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
