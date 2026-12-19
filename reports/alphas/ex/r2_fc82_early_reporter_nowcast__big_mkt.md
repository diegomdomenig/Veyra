# r2_fc82_early_reporter_nowcast__big_mkt

__big (larger half by market cap); neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.00** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.92 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.01 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 24% / 14% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 2.13 |
| IC t-stat (Newey-West, 10 lags) | 4.75 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0200 / 4.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.98 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 2.07% |
| daily turnover | 12.3% |
| cost-model cost a year | 3.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.65% / 2.14% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 50% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.90.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.76 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.92 | 0.76 |
| residual Sharpe after momentum and reversal | 0.92 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.77 |
| rank IC x 100 | 0.40 | 0.38 |
| IC t-stat | 4.75 | 3.93 |
| P&L t-stat, gross, unsmoothed | 2.98 | 2.48 |
| Sharpe, gross, best-net half-life | 1.00 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.41 |
| best-net half-life | 5 | 5 |
| style R² | 0.18 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.00 | **0.92** | 0.22 | -0.02 | 0.11 |
| unsmoothed (h0) | 0.92 | 0.85 | 0.14 | -0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.09 | 0.13 | 0.02 | -0.04 | 0.05 | 0.28 | 0.05 | 0.30 | 0.01 | -0.24 | -0.21 | -0.21 | -0.18 | 0.22 | 0.18 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.92 | 0.98% | 3.05% | 24.2% |
| 2 | 0.28 | 0.77 | 1.23% | 1.96% | 15.6% |
| 5 | 0.55 | 1.00 | 2.07% | 1.55% | 12.3% |
| 10 | 0.49 | 0.94 | 1.73% | 1.41% | 11.2% |
| 20 | 0.54 | 0.74 | 1.90% | 0.47% | 3.7% |
| 40 | 0.53 | 0.70 | 1.83% | 0.36% | 2.8% |
| 60 | 0.51 | 0.67 | 1.78% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.31 | 0.22 | 0.20 | 0.22 | 0.21 | 0.22 | 0.23 | 0.19 | 0.28 | 0.28 | 0.31 | 0.28 | 0.29 | 0.22 | 0.27 | 0.19 | 0.16 | 0.16 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.54 | -0.07 | 0.45 | -0.45 | 0.54 | -0.07 |
| 2013 | -0.04 | -0.02 | -0.80 | -0.43 | -1.53 | -0.02 | -0.80 |
| 2014 | 0.74 | 1.62 | 1.06 | 2.22 | 1.36 | 1.62 | 1.06 |
| 2015 | 0.09 | 1.48 | 0.98 | 0.48 | -0.41 | 1.48 | 0.98 |
| 2016 | 0.22 | -0.23 | -0.66 | 0.23 | -0.43 | -0.23 | -0.66 |
| 2017 | 0.60 | 1.65 | 1.04 | 2.86 | 1.94 | 1.65 | 1.04 |
| 2018 | 0.39 | 2.08 | 1.61 | 1.83 | 1.17 | 2.08 | 1.61 |
| 2019 | 0.94 | 1.62 | 1.17 | 2.16 | 1.48 | 1.62 | 1.17 |
| 2020 | 0.63 | 1.71 | 1.41 | 0.84 | 0.35 | 1.71 | 1.41 |
| 2021 | 0.32 | -0.18 | -0.54 | -0.66 | -1.22 | -0.18 | -0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.00

- Top 1% of name-days: 49% of the gross P&L (24% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 3.79% against 3.78%).
- Against the market: long side 1.65% a year (Sharpe 0.47), short side 2.14% (Sharpe 0.82; positive = its names lagged the market); long share 44%. Raw: long 5.92%, short -2.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.04% | -0.11 | 0.02 |
| mid | 24% | 0.91% | 0.58 | 0.20 |
| high | 77% | 2.92% | 0.90 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| THO@2004-01-02 | THO | 0.170% | 4.5% | 1145 |
| HQY@2014-07-31 | HQY | -0.151% | -4.0% | 512 |
| NAV@2004-01-02 | NAV | 0.149% | 3.9% | 621 |
| HEI@2004-01-02 | HEI | -0.139% | -3.7% | 914 |
| BURL@2013-10-02 | BURL | 0.134% | 3.5% | 758 |
| VEEV@2013-10-16 | VEEV | 0.131% | 3.5% | 822 |
| SNPS@2004-01-02 | SNPS | 0.127% | 3.3% | 1323 |
| GWW@2004-01-02 | GWW | 0.116% | 3.1% | 440 |
| PAY@2005-04-29 | PAY | 0.112% | 3.0% | 492 |
| HPQ@2004-01-02 | HPQ | -0.110% | -2.9% | 1489 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-04-20 | SKX@2004-01-02 | SKX | -0.03975 | -27.0% | 1.0750% | 2.8% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | 0.02026 | 42.1% | 0.8525% | 2.3% |  |
| 2018-01-24 | GWW@2004-01-02 | GWW | 0.04463 | 18.5% | 0.8270% | 2.2% |  |
| 2021-06-10 | GME@2004-01-02 | GME | -0.02564 | -27.2% | 0.6964% | 1.8% |  |
| 2020-09-01 | ZM@2019-04-18 | ZM | -0.01652 | 40.8% | -0.6739% | -1.8% |  |
| 2019-08-29 | OLLI@2015-07-16 | OLLI | 0.01963 | -27.5% | -0.5404% | -1.4% |  |
| 2015-11-20 | MENT@2004-01-02 | MENT | 0.01486 | -35.7% | -0.5310% | -1.4% |  |
| 2016-06-08 | PAY@2005-04-29 | PAY | -0.02113 | -24.7% | 0.5210% | 1.4% |  |
| 2017-09-01 | HPEw@2015-10-19 | HPE | -0.02461 | -20.8% | 0.5111% | 1.4% |  |
| 2019-10-22 | HHCw@2010-11-05 | HHC | -0.03100 | -15.9% | 0.4916% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.92

- Top 1% of name-days: 13% of the gross P&L (19% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 4.17% against 4.16%).
- Against the market: long side 1.82% a year (Sharpe 0.45), short side 2.34% (Sharpe 0.69; positive = its names lagged the market); long share 44%. Raw: long 5.94%, short -1.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.01% | 0.02 | 0.01 |
| mid | 27% | 1.11% | 0.53 | 0.15 |
| high | 73% | 3.04% | 0.78 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VEEV@2013-10-16 | VEEV | 0.354% | 8.5% | 488 |
| ZM@2019-04-18 | ZM | -0.294% | -7.1% | 125 |
| BURL@2013-10-02 | BURL | 0.208% | 5.0% | 413 |
| SNPS@2004-01-02 | SNPS | 0.201% | 4.8% | 699 |
| HEI@2004-01-02 | HEI | -0.194% | -4.7% | 565 |
| KORS@2011-12-15 | CPRI | 0.170% | 4.1% | 379 |
| SIG@2004-11-16 | SIG | 0.168% | 4.0% | 469 |
| FL@2004-01-02 | FL | 0.168% | 4.0% | 141 |
| MIDD@2004-01-02 | MIDD | -0.162% | -3.9% | 503 |
| CSC@2004-01-02 | CSC | 0.157% | 3.8% | 218 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-01 | ZM@2019-04-18 | ZM | -0.05051 | 40.8% | -2.0601% | -5.0% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | 0.03789 | 42.1% | 1.5942% | 3.8% |  |
| 2016-03-03 | CIEN@2004-01-02 | CIEN | -0.06090 | -18.0% | 1.0939% | 2.6% |  |
| 2020-08-28 | NTNX@2016-09-30 | NTNX | 0.03664 | 29.2% | 1.0687% | 2.6% |  |
| 2016-03-04 | HRB@2004-01-02 | HRB | 0.06620 | -15.6% | -1.0343% | -2.5% |  |
| 2013-11-22 | SPLK@2012-04-19 | SPLK | 0.04434 | 22.8% | 1.0112% | 2.4% |  |
| 2015-11-20 | MENT@2004-01-02 | MENT | 0.02541 | -35.7% | -0.9082% | -2.2% |  |
| 2015-05-27 | KORS@2011-12-15 | KORS | -0.03711 | -24.2% | 0.8980% | 2.2% |  |
| 2015-12-03 | VRNT@2004-01-02 | VRNT | 0.06437 | -13.9% | -0.8951% | -2.2% |  |
| 2018-03-02 | NKTR@2004-01-02 | NKTR | -0.03801 | 21.7% | -0.8236% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.31 | 0.66 |

## Trials

Trials in this window, every evaluation counted: **90,463**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
