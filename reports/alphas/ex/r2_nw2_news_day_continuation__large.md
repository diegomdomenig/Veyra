# r2_nw2_news_day_continuation__large

As main, large half only (market-cap rank <= 1,000).

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.04** |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.03 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.01 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 300% / 22% / -132% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.69 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.41% / 0.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | -0.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.37 | -0.29 |
| residual Sharpe after momentum and reversal | 0.03 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | -0.12 |
| rank IC x 100 | -0.03 | -0.02 |
| IC t-stat | -0.69 | -0.51 |
| P&L t-stat, gross, unsmoothed | -1.17 | -0.96 |
| Sharpe, gross, best-net half-life | 0.04 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.04 | **0.03** | 0.12 | -0.06 | 0.09 |
| unsmoothed (h0) | -0.37 | -0.18 | 0.01 | -0.44 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.14 | -0.06 | 0.09 | -0.02 | -0.05 | 0.25 | 0.10 | 0.10 | 0.06 | -0.11 | -0.11 | -0.08 | -0.05 | 0.08 | 0.10 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.02 | -0.37 | -13.07% | 10.44% | 82.8% |
| 2 | -1.21 | -0.11 | -5.63% | 4.85% | 38.5% |
| 5 | -1.06 | -0.19 | -3.69% | 2.76% | 21.9% |
| 10 | -0.93 | -0.23 | -2.60% | 1.71% | 13.6% |
| 20 | -0.79 | -0.23 | -1.84% | 1.06% | 8.4% |
| 40 | -0.48 | -0.01 | -0.98% | 0.72% | 5.7% |
| 60 | -0.39 | 0.04 | -0.79% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.07 | -0.04 | -0.04 | 0.02 | 0.02 | 0.02 | -0.02 | -0.04 | -0.03 | -0.06 | -0.04 | -0.04 | -0.08 | -0.05 | 0.01 | 0.05 | 0.05 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | -0.07 | -0.59 | -0.01 | -2.21 | -0.07 | -0.59 |
| 2013 | -0.29 | -1.09 | -1.57 | 0.12 | -2.28 | -1.09 | -1.57 |
| 2014 | -0.23 | -0.71 | -1.21 | -1.90 | -4.18 | -0.71 | -1.21 |
| 2015 | 0.04 | 1.10 | 0.68 | 0.29 | -1.58 | 1.10 | 0.68 |
| 2016 | -0.11 | -1.30 | -1.77 | -2.22 | -3.95 | -1.30 | -1.77 |
| 2017 | 0.00 | 1.29 | 0.83 | 0.82 | -1.12 | 1.29 | 0.83 |
| 2018 | 0.16 | 2.40 | 1.95 | 1.25 | -0.47 | 2.40 | 1.95 |
| 2019 | -0.17 | -0.89 | -1.35 | -3.00 | -4.80 | -0.89 | -1.35 |
| 2020 | -0.04 | -0.99 | -1.33 | -0.03 | -0.90 | -0.99 | -1.33 |
| 2021 | 0.25 | 0.71 | 0.32 | 0.43 | -1.09 | 0.71 | 0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.04

- Top 1% of name-days: 300% of the gross P&L (22% of the absolute contributions); top 10 names: -132%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.01% against 0.07%).
- Against the market: long side -0.41% a year (Sharpe -0.16), short side 0.48% (Sharpe 0.20; positive = its names lagged the market); long share -603%. Raw: long 7.45%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 429% | 0.31% | 0.57 | 0.05 |
| mid | 349% | 0.25% | 0.22 | 0.28 |
| high | -677% | -0.49% | -0.30 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.233% | -323.8% | 489 |
| VRX@2004-01-02 | BHC | 0.216% | 299.6% | 2517 |
| CSIQ@2006-11-09 | CSIQ | -0.142% | -197.7% | 2142 |
| PAH@2014-01-23 | ESI | -0.136% | -189.5% | 1742 |
| APPY@2007-08-28 | RIOT | 0.102% | 141.2% | 188 |
| NKTR@2004-01-02 | NKTR | 0.094% | 130.1% | 2517 |
| TXG@2019-09-12 | TXG | 0.084% | 116.8% | 330 |
| BMRN@2004-01-02 | BMRN | -0.083% | -115.3% | 2517 |
| RTN@2004-01-02 |  | 0.082% | 113.5% | 2096 |
| KRNT@2015-04-02 | KRNT | -0.077% | -106.6% | 444 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | CSIQ@2006-11-09 | CSIQ | -0.04313 | 20.6% | -0.8888% | -123.5% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | 0.02623 | -30.0% | -0.7864% | -109.3% |  |
| 2021-08-05 | AVXL@2015-10-28 | AVXL | -0.06250 | 10.7% | -0.6682% | -92.9% |  |
| 2020-02-25 | MRNA@2018-12-07 | MRNA | -0.01976 | 27.8% | -0.5495% | -76.4% |  |
| 2018-01-03 | APPY@2007-08-28 | RIOT | -0.04244 | -12.7% | 0.5385% | 74.8% |  |
| 2020-03-16 | MRNA@2018-12-07 | MRNA | -0.02130 | 24.4% | -0.5189% | -72.1% |  |
| 2013-07-09 | CSIQ@2006-11-09 | CSIQ | -0.03792 | -12.7% | 0.4806% | 66.8% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | 0.01741 | 27.4% | 0.4769% | 66.3% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00639 | -72.0% | 0.4601% | 64.0% |  |
| 2020-02-26 | MRNA@2018-12-07 | MRNA | -0.01908 | 22.7% | -0.4337% | -60.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.37

- Top 1% of name-days: 153% of the gross P&L (15% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -2.01% against -2.39%).
- Against the market: long side -2.37% a year (Sharpe -0.45), short side -0.05% (Sharpe -0.01; positive = its names lagged the market); long share 98%. Raw: long 5.39%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | 0.56% | 0.39 | 0.03 |
| mid | -14% | 0.35% | 0.10 | 0.23 |
| high | 138% | -3.30% | -0.60 | 0.71 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.671% | -28.1% | 847 |
| BIIB@2004-01-02 | BIIB | -0.382% | 16.0% | 428 |
| MDV@2006-03-15 | MDVN | -0.326% | 13.7% | 102 |
| SNAP@2017-03-02 | SNAP | -0.272% | 11.4% | 55 |
| DXCM@2005-04-14 | DXCM | 0.271% | -11.3% | 107 |
| BPMC@2015-04-30 | BPMC | -0.254% | 10.6% | 61 |
| SOLR@2008-07-24 |  | -0.246% | 10.3% | 6 |
| ALNY@2004-05-28 | ALNY | 0.243% | -10.2% | 313 |
| PCG@2004-01-02 | PCG | -0.236% | 9.9% | 271 |
| ALLK@2018-07-19 | ALLK | -0.231% | 9.7% | 28 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.09479 | 44.0% | -4.1684% | 17.5% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | 0.05699 | -51.9% | -2.9553% | 12.4% |  |
| 2020-06-25 | GEB@2004-01-02 | INO | 0.06704 | 30.9% | 2.0728% | -8.7% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | -0.05155 | 37.5% | -1.9354% | 8.1% |  |
| 2021-01-28 | VIR@2019-10-11 | VIR | 0.06528 | -29.3% | -1.9127% | 8.0% |  |
| 2020-02-07 | TTWO@2004-01-02 | TTWO | -0.16004 | -11.9% | 1.8968% | -8.0% |  |
| 2016-03-31 | MDV@2006-03-15 | MDVN | -0.07936 | 23.0% | -1.8232% | 7.6% |  |
| 2020-03-12 | AER@2006-11-21 | AER | -0.04584 | -32.9% | 1.5099% | -6.3% |  |
| 2017-10-26 | CELG@2004-01-02 | CELG | -0.09136 | -16.4% | 1.4954% | -6.3% |  |
| 2018-11-15 | PCG@2004-01-02 | PCG | -0.04733 | -30.7% | 1.4517% | -6.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.03 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **24,236**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
