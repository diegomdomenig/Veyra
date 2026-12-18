# r2_fq16_loss_firm_rd_driven__big

Main score in the more liquid half (63-session dollar volume; names outside at 0).

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.04 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.12 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 20% / 65% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.52 |
| IC t-stat (Newey-West, 10 lags) | 4.67 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0099 / 4.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.88 |
| Sharpe, net, traded one session later | 0.81 |
| Sharpe, net of the cost model ($100M) | 0.68 |
| annual return, net of 5 bps | 6.19% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.77% / 2.01% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.80 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.89 | 0.71 |
| residual Sharpe after momentum and reversal | 1.04 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.95 |
| rank IC x 100 | 0.26 | 0.30 |
| IC t-stat | 4.67 | 4.94 |
| P&L t-stat, gross, unsmoothed | 2.88 | 2.13 |
| Sharpe, gross, best-net half-life | 0.99 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.88 | 0.72 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.99 | **1.04** | 0.16 | -0.18 | 0.02 |
| unsmoothed (h0) | 0.89 | 0.90 | 0.19 | -0.11 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.05 | -0.04 | 0.03 | -0.02 | -0.06 | 0.07 | 0.10 | 0.07 | 0.05 | -0.08 | -0.06 | 0.04 | -0.05 | 0.08 | 0.04 | 0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.75 | 0.89 | 6.21% | 0.93% | 7.4% |
| 2 | 0.85 | 0.98 | 6.36% | 0.69% | 5.5% |
| 5 | 0.84 | 0.96 | 6.16% | 0.61% | 4.8% |
| 10 | 0.80 | 0.91 | 5.76% | 0.56% | 4.5% |
| 20 | 0.79 | 0.89 | 5.60% | 0.52% | 4.1% |
| 40 | 0.83 | 0.94 | 5.86% | 0.49% | 3.9% |
| 60 | 0.88 | 0.99 | 6.19% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.25 | 0.25 | 0.22 | 0.22 | 0.21 | 0.21 | 0.23 | 0.22 | 0.23 | 0.20 | 0.21 | 0.20 | 0.21 | 0.19 | 0.19 | 0.21 | 0.20 | 0.21 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 2.53 | 2.46 | 1.68 | 1.58 | 2.53 | 2.46 |
| 2013 | -0.10 | 0.75 | 0.66 | 0.72 | 0.57 | 0.75 | 0.66 |
| 2014 | 0.01 | 0.97 | 0.88 | 0.57 | 0.42 | 0.97 | 0.88 |
| 2015 | 0.31 | 0.71 | 0.59 | 0.73 | 0.54 | 0.71 | 0.59 |
| 2016 | 0.22 | -0.21 | -0.32 | -0.06 | -0.21 | -0.21 | -0.32 |
| 2017 | 0.12 | -1.17 | -1.32 | -0.93 | -1.16 | -1.17 | -1.32 |
| 2018 | 0.34 | 1.45 | 1.33 | 1.42 | 1.26 | 1.45 | 1.33 |
| 2019 | 0.20 | 0.54 | 0.41 | 1.24 | 1.08 | 0.54 | 0.41 |
| 2020 | 0.56 | 1.31 | 1.18 | 1.89 | 1.72 | 1.31 | 1.18 |
| 2021 | 0.58 | 1.50 | 1.36 | 0.88 | 0.70 | 1.50 | 1.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.99

- Top 1% of name-days: 29% of the gross P&L (20% of the absolute contributions); top 10 names: 65%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 6.70% against 6.92%).
- Against the market: long side 4.77% a year (Sharpe 0.55), short side 2.01% (Sharpe 0.24; positive = its names lagged the market); long share 70%. Raw: long 12.63%, short -5.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.08% | 0.14 | 0.02 |
| mid | 41% | 2.82% | 0.54 | 0.42 |
| high | 58% | 4.02% | 0.78 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 1.164% | 16.8% | 2517 |
| SGEN@2004-01-02 | SGEN | 0.807% | 11.7% | 2476 |
| ISIS@2004-01-02 | IONS | 0.493% | 7.1% | 2317 |
| BVSN@2004-01-02 | BVSN | -0.484% | -7.0% | 224 |
| ARIA@2004-01-02 |  | 0.447% | 6.5% | 1216 |
| AVII@2004-01-02 | SRPT | 0.442% | 6.4% | 2327 |
| BMRN@2004-01-02 | BMRN | 0.430% | 6.2% | 2481 |
| VRTX@2004-01-02 | VRTX | 0.407% | 5.9% | 2517 |
| MDV@2006-03-15 |  | 0.405% | 5.9% | 1155 |
| NVAX@2004-01-02 | NVAX | 0.402% | 5.8% | 907 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.04212 | 199.7% | 8.4125% | 12.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.03147 | 97.6% | -3.0725% | -4.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01016 | 295.4% | -3.0008% | -4.3% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.03548 | -66.0% | 2.3412% | 3.4% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.04104 | 55.4% | 2.2720% | 3.3% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.03532 | 57.2% | 2.0201% | 2.9% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.03591 | 54.5% | -1.9553% | -2.8% |  |
| 2012-01-10 | REGN@2004-01-02 | REGN | 0.13607 | 13.7% | 1.8619% | 2.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.01927 | 87.0% | 1.6764% | 2.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01768 | -92.8% | 1.6404% | 2.4% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.89

- Top 1% of name-days: 37% of the gross P&L (14% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 6.80% against 7.40%).
- Against the market: long side 5.36% a year (Sharpe 0.56), short side 1.85% (Sharpe 0.21; positive = its names lagged the market); long share 74%. Raw: long 13.17%, short -5.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 47% | 3.48% | 0.54 | 0.43 |
| high | 53% | 3.92% | 0.68 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGEN@2004-01-02 | SGEN | 0.810% | 11.0% | 2412 |
| AVII@2004-01-02 | SRPT | 0.794% | 10.7% | 2202 |
| REGN@2004-01-02 | REGN | 0.742% | 10.0% | 137 |
| ALNY@2004-05-28 | ALNY | -0.619% | -8.4% | 2126 |
| VRTX@2004-01-02 | VRTX | 0.599% | 8.1% | 1106 |
| NVAX@2004-01-02 | NVAX | 0.477% | 6.4% | 906 |
| MNKD@2004-07-28 | MNKD | 0.469% | 6.3% | 425 |
| EXAS@2004-01-02 | EXAS | -0.467% | -6.3% | 1422 |
| TSRO@2012-06-28 |  | -0.444% | -6.0% | 759 |
| CRM@2004-06-23 | CRM | 0.408% | 5.5% | 1040 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.06484 | 199.7% | 12.9511% | 17.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.04393 | 97.6% | -4.2889% | -5.8% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.06469 | 54.5% | -3.5222% | -4.8% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.04806 | 55.4% | 2.6606% | 3.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.02365 | 108.0% | -2.5542% | -3.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.02620 | -92.8% | 2.4307% | 3.3% | yes |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.02958 | 66.3% | 1.9623% | 2.7% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.02675 | 70.5% | 1.8873% | 2.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.01604 | 112.2% | -1.7990% | -2.4% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.02642 | -66.0% | 1.7432% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.19 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **29,766**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
