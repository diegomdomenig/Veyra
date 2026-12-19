# r2_an32_pt_rev_own_prev__ctrl_mom

Control: the stock's own 42-session log return through t-1 on the main's names (is the book price momentum?).

Family AN, catalogue idea AN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.51** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.49 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.47 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 28% / 35% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 1.05 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 1.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 2.03% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.18% / 0.65% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.12 | -0.08 |
| residual Sharpe after momentum and reversal | 0.49 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.31 |
| rank IC x 100 | 0.10 | 0.12 |
| IC t-stat | 1.05 | 1.10 |
| P&L t-stat, gross, unsmoothed | -0.36 | -0.28 |
| Sharpe, gross, best-net half-life | 0.51 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.66 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.51 | **0.49** | 0.97 | -0.16 | 0.65 |
| unsmoothed (h0) | -0.12 | 0.10 | 0.52 | -0.78 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.22 | 0.09 | 0.06 | -0.05 | -0.09 | 0.75 | 0.09 | 0.26 | 0.28 | -0.28 | -0.30 | -0.25 | -0.21 | 0.21 | 0.66 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | -0.12 | -4.01% | 2.94% | 23.3% |
| 2 | -0.32 | -0.04 | -2.03% | 1.53% | 12.2% |
| 5 | -0.17 | 0.05 | -1.04% | 1.13% | 8.9% |
| 10 | -0.01 | 0.18 | -0.06% | 0.89% | 7.0% |
| 20 | 0.16 | 0.32 | 0.92% | 0.70% | 5.5% |
| 40 | 0.32 | 0.47 | 1.78% | 0.56% | 4.5% |
| 60 | 0.37 | 0.51 | 2.03% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.08 | 0.11 | 0.15 | 0.15 | 0.15 | 0.16 | 0.14 | 0.16 | 0.14 | 0.15 | 0.17 | 0.17 | 0.15 | 0.18 | 0.16 | 0.21 | 0.20 | 0.24 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | 0.19 | 0.03 | -1.21 | -2.02 | 0.19 | 0.03 |
| 2013 | 0.11 | 1.24 | 1.05 | 0.07 | -0.85 | 1.24 | 1.05 |
| 2014 | 0.07 | 1.31 | 1.12 | 2.41 | 1.87 | 1.31 | 1.12 |
| 2015 | 0.33 | 1.25 | 1.13 | 0.73 | 0.29 | 1.25 | 1.13 |
| 2016 | 0.05 | -0.77 | -0.95 | 0.13 | -0.39 | -0.77 | -0.95 |
| 2017 | 0.00 | 1.06 | 0.92 | 0.19 | -0.15 | 1.06 | 0.92 |
| 2018 | 0.17 | 1.16 | 1.01 | -0.73 | -1.39 | 1.16 | 1.01 |
| 2019 | 0.14 | -0.95 | -1.11 | -0.31 | -1.02 | -0.95 | -1.11 |
| 2020 | 0.01 | 0.22 | 0.13 | -1.49 | -1.80 | 0.22 | 0.13 |
| 2021 | 0.26 | 0.81 | 0.67 | -0.78 | -1.36 | 0.81 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.51

- Top 1% of name-days: 1% of the gross P&L (28% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 2.53% against 2.79%).
- Against the market: long side 2.18% a year (Sharpe 0.54), short side 0.65% (Sharpe 0.18; positive = its names lagged the market); long share 77%. Raw: long 10.01%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.06% | 0.03 | 0.19 |
| mid | 49% | 1.37% | 0.51 | 0.33 |
| high | 49% | 1.37% | 0.43 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZYNE@2015-08-05 | ZYNE | -0.246% | -8.8% | 425 |
| NKTR@2004-01-02 | NKTR | 0.221% | 7.9% | 2363 |
| INHX@2004-06-04 |  | 0.212% | 7.6% | 40 |
| ESPR@2013-06-26 | ESPR | 0.185% | 6.6% | 1762 |
| VSI@2009-10-28 | VSI | 0.170% | 6.1% | 1469 |
| NVDA@2004-01-02 | NVDA | 0.168% | 6.0% | 2517 |
| AXON@2015-06-11 | AXON | 0.162% | 5.8% | 88 |
| CWEI@2004-01-02 |  | -0.156% | -5.6% | 1340 |
| CLVS@2011-11-16 | CLVS | 0.133% | 4.8% | 1913 |
| MNK@2013-07-01 | MNK | 0.129% | 4.6% | 479 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.01449 | 140.1% | 2.0300% | 7.3% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.02498 | 52.5% | -1.3114% | -4.7% |  |
| 2018-01-08 | AXON@2015-06-11 | AXON | -0.01722 | -57.0% | 0.9810% | 3.5% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.01111 | 78.6% | -0.8739% | -3.1% |  |
| 2017-08-09 | VSI@2009-10-28 | VSI | -0.02267 | -36.5% | 0.8267% | 3.0% |  |
| 2015-08-14 | AAVL@2014-07-31 | AAVL | -0.02909 | -27.6% | 0.8035% | 2.9% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.01076 | 72.7% | 0.7820% | 2.8% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.01536 | 50.0% | -0.7687% | -2.8% |  |
| 2017-12-11 | OSTK@2004-01-02 | OSTK | 0.03478 | 22.0% | 0.7659% | 2.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00509 | 145.0% | 0.7373% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: 61% of the gross P&L (25% of the absolute contributions); top 10 names: -235%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -1.05% against -0.82%).
- Against the market: long side 0.19% a year (Sharpe 0.05), short side -1.02% (Sharpe -0.20; positive = its names lagged the market); long share -23%. Raw: long 8.07%, short -8.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | -0.30% | -0.12 | 0.15 |
| mid | 139% | -1.14% | -0.34 | 0.31 |
| high | -75% | 0.62% | 0.15 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KITE@2014-06-20 | KITE | 0.698% | -84.7% | 87 |
| SOLR@2008-07-24 |  | 0.396% | -48.0% | 241 |
| AXON@2015-06-11 | AXON | 0.381% | -46.2% | 42 |
| ZYNE@2015-08-05 | ZYNE | -0.313% | 38.0% | 126 |
| MNK@2013-07-01 | MNK | 0.252% | -30.6% | 252 |
| AAOI@2013-09-26 | AAOI | -0.238% | 28.9% | 386 |
| NKTR@2004-01-02 | NKTR | 0.214% | -26.0% | 839 |
| MRTX@2013-07-15 | MRTX | 0.187% | -22.7% | 545 |
| TROX@2012-06-18 | TROX | 0.186% | -22.6% | 135 |
| TDSC@2004-01-02 | DDD | 0.174% | -21.1% | 961 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.11823 | 28.0% | 3.3107% | -40.2% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | -0.11973 | 21.2% | -2.5398% | 30.9% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.04290 | 52.5% | -2.2522% | 27.4% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.03215 | -60.6% | 1.9474% | -23.7% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.02447 | 73.9% | 1.8072% | -22.0% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.05275 | -34.1% | -1.7973% | 21.8% |  |
| 2017-10-03 | ZYNE@2015-08-05 | ZYNE | -0.14146 | 12.5% | -1.7744% | 21.6% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.03221 | 51.7% | -1.6656% | 20.2% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.04531 | -35.5% | 1.6087% | -19.5% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.03053 | -51.9% | 1.5828% | -19.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.10 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **91,114**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
