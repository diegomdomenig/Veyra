# r2_fc82_early_reporter_nowcast__sic_mkt

__sic (2-digit SIC peers weighted by market cap, FC82 c); neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.04 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.23 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -134% / 16% / 52% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.65 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0069 / 2.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / -0.54% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.91.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.01 | 0.02 |
| residual Sharpe after momentum and reversal | -0.04 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.11 |
| rank IC x 100 | 0.29 | 0.36 |
| IC t-stat | 2.65 | 3.00 |
| P&L t-stat, gross, unsmoothed | 0.02 | 0.05 |
| Sharpe, gross, best-net half-life | 0.15 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.15 | **-0.04** | 0.19 | 0.03 | 0.12 |
| unsmoothed (h0) | 0.01 | -0.05 | 0.18 | -0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | 0.07 | 0.07 | -0.07 | 0.13 | 0.27 | -0.02 | 0.33 | 0.02 | -0.30 | -0.23 | -0.12 | -0.11 | 0.24 | 0.21 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 0.01 | -4.19% | 3.97% | 31.5% |
| 2 | -0.49 | 0.04 | -2.52% | 2.49% | 19.8% |
| 5 | -0.35 | 0.10 | -1.47% | 1.65% | 13.1% |
| 10 | -0.29 | 0.08 | -1.05% | 1.09% | 8.6% |
| 20 | -0.25 | 0.03 | -0.85% | 0.71% | 5.7% |
| 40 | -0.14 | 0.09 | -0.44% | 0.49% | 3.9% |
| 60 | -0.05 | 0.15 | -0.16% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.26 | 0.24 | 0.27 | 0.22 | 0.28 | 0.25 | 0.25 | 0.20 | 0.20 | 0.18 | 0.13 | 0.20 | 0.24 | 0.22 | 0.26 | 0.28 | 0.19 | 0.11 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 1.21 | 0.90 | -2.14 | -3.05 | 1.21 | 0.90 |
| 2013 | 0.20 | 0.30 | -0.08 | 0.26 | -0.80 | 0.30 | -0.08 |
| 2014 | -0.03 | -1.13 | -1.42 | -0.13 | -1.04 | -1.13 | -1.42 |
| 2015 | 0.16 | -0.21 | -0.43 | -0.02 | -0.78 | -0.21 | -0.43 |
| 2016 | 0.16 | -1.00 | -1.20 | -0.67 | -1.42 | -1.00 | -1.20 |
| 2017 | 0.68 | 1.20 | 0.96 | 0.13 | -0.65 | 1.20 | 0.96 |
| 2018 | 0.69 | 2.14 | 1.95 | 0.72 | 0.06 | 2.14 | 1.95 |
| 2019 | 0.44 | -0.66 | -0.83 | -0.10 | -0.79 | -0.66 | -0.83 |
| 2020 | 0.60 | 1.18 | 1.04 | 0.22 | -0.23 | 1.18 | 1.04 |
| 2021 | 0.12 | -1.86 | -2.06 | 1.08 | 0.46 | -1.86 | -2.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.15

- Top 1% of name-days: -134% of the gross P&L (16% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.76% against 0.51%).
- Against the market: long side 1.05% a year (Sharpe 0.46), short side -0.54% (Sharpe -0.31; positive = its names lagged the market); long share 207%. Raw: long 8.91%, short -8.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -53% | -0.27% | -0.22 | 0.35 |
| mid | 42% | 0.21% | 0.15 | 0.34 |
| high | 111% | 0.56% | 0.39 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.074% | 14.6% | 2517 |
| SIG@2004-11-16 | SIG | 0.072% | 14.3% | 2517 |
| KFY@2004-01-02 | KFY | 0.071% | 14.0% | 2517 |
| AVGO@2009-08-06 | AVGO | -0.066% | -13.1% | 2517 |
| PANW@2012-07-20 | PANW | -0.061% | -12.1% | 2120 |
| ETSY@2015-04-16 | ETSY | 0.061% | 12.1% | 1449 |
| AMBA@2012-10-10 | AMBA | -0.060% | -11.9% | 2067 |
| TTD@2016-09-21 | TTD | 0.060% | 11.8% | 1070 |
| CRM@2004-06-23 | CRM | 0.058% | 11.5% | 2517 |
| MELI@2007-08-10 | MELI | 0.057% | 11.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00154 | 281.1% | -0.4323% | -8.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00268 | 140.1% | 0.3761% | 7.5% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00771 | -48.6% | -0.3742% | -7.4% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.00617 | 43.1% | -0.2657% | -5.3% |  |
| 2012-11-07 | JRCC@2005-01-25 | JRCC | -0.00856 | -30.0% | 0.2569% | 5.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00084 | 295.4% | -0.2489% | -4.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00200 | 124.5% | -0.2489% | -4.9% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00292 | 71.9% | -0.2098% | -4.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00255 | 76.3% | -0.1949% | -3.9% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00401 | 47.2% | 0.1891% | 3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: -7805% of the gross P&L (25% of the absolute contributions); top 10 names: -1198%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.58% against 0.03%).
- Against the market: long side -0.01% a year (Sharpe -0.00), short side 0.05% (Sharpe 0.01; positive = its names lagged the market); long share -34%. Raw: long 7.83%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3089% | -1.03% | -0.32 | 0.36 |
| mid | -595% | -0.20% | -0.06 | 0.33 |
| high | 3783% | 1.26% | 0.42 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | 0.361% | 1087.2% | 348 |
| APOL@2004-01-02 |  | -0.304% | -917.3% | 585 |
| BBBY@2004-01-02 | BBBY | 0.298% | 898.3% | 674 |
| GES@2004-01-02 | GES | -0.288% | -868.7% | 928 |
| BKS@2004-01-02 | BKS | -0.250% | -753.8% | 706 |
| PSMT@2004-01-02 | PSMT | 0.240% | 722.5% | 1566 |
| MU@2004-01-02 | MU | -0.237% | -713.6% | 1026 |
| RI@2004-01-02 | RT | -0.217% | -652.6% | 636 |
| METH@2004-01-09 | MEI | -0.211% | -635.1% | 1145 |
| ATU@2004-01-02 | EPAC | 0.211% | 634.6% | 912 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.03112 | 124.5% | -3.8739% | -1168.6% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.02934 | 69.1% | -2.0278% | -611.7% |  |
| 2020-03-18 | SIG@2004-11-16 | SIG | 0.03885 | -33.0% | -1.2830% | -387.1% |  |
| 2018-06-12 | LE@2014-04-07 | LE | 0.04215 | 27.2% | 1.1479% | 346.3% |  |
| 2015-09-11 | ZUMZ@2005-05-06 | ZUMZ | 0.03371 | -32.5% | -1.0941% | -330.0% |  |
| 2020-06-18 | ABM@2004-01-02 | ABM | 0.05279 | 20.0% | 1.0548% | 318.2% |  |
| 2020-03-18 | GES@2004-01-02 | GES | -0.02698 | -38.1% | 1.0273% | 309.9% |  |
| 2013-09-19 | PIR@2004-01-02 | PIR | 0.07330 | -13.9% | -1.0156% | -306.4% |  |
| 2015-09-30 | CUDA@2013-11-06 | CUDA | -0.02998 | -33.8% | 1.0147% | 306.1% |  |
| 2018-03-22 | LE@2014-04-07 | LE | 0.03849 | 26.1% | 1.0050% | 303.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.28 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **90,183**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
