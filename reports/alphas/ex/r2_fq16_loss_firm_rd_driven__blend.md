# r2_fq16_loss_firm_rd_driven__blend

Loss firms: mean of the ranks of the main score and __share (R&D's share of the loss).

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.14** |
| Sharpe, gross, unsmoothed | 1.10 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 1.14 / 1.09 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.34 / 1.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 13% / 14% |
| rank IC (1 session ahead), mean | 0.0080 |
| IC information ratio, annualised | 1.69 |
| IC t-stat (Newey-West, 10 lags) | 4.96 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0090 / 5.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.26 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.99 |
| Sharpe, net, traded one session later | 0.99 |
| Sharpe, net of the cost model ($100M) | 0.49 |
| annual return, net of 5 bps | 4.55% |
| daily turnover | 3.7% |
| cost-model cost a year | 2.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.53% / 1.67% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.99 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 1.10 | 0.94 |
| residual Sharpe after momentum and reversal | 1.14 | 1.13 |
| Sharpe, gross, returns clipped at ±30% | 1.34 | 1.18 |
| rank IC x 100 | 0.80 | 1.08 |
| IC t-stat | 4.96 | 5.74 |
| P&L t-stat, gross, unsmoothed | 3.26 | 2.74 |
| Sharpe, gross, best-net half-life | 1.14 | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.99 | 0.87 |
| best-net half-life | 40 | 40 |
| style R² | 0.13 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.14 | **1.14** | 0.24 | -0.08 | 0.06 |
| unsmoothed (h0) | 1.10 | 1.09 | 0.23 | -0.07 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.12 | 0.01 | 0.01 | 0.02 | -0.09 | 0.20 | 0.07 | 0.19 | 0.07 | -0.18 | -0.21 | -0.04 | -0.17 | 0.17 | 0.13 | 1.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.93 | 1.10 | 4.48% | 0.60% | 4.8% |
| 2 | 0.95 | 1.12 | 4.59% | 0.53% | 4.2% |
| 5 | 0.94 | 1.10 | 4.48% | 0.51% | 4.0% |
| 10 | 0.92 | 1.07 | 4.37% | 0.49% | 3.9% |
| 20 | 0.91 | 1.06 | 4.27% | 0.48% | 3.8% |
| 40 | 0.99 | 1.14 | 4.55% | 0.46% | 3.7% |
| 60 | 0.95 | 1.11 | 4.31% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.80 | 0.80 | 0.82 | 0.80 | 0.81 | 0.81 | 0.80 | 0.79 | 0.76 | 0.76 | 0.76 | 0.75 | 0.73 | 0.71 | 0.72 | 0.72 | 0.73 | 0.71 | 0.74 | 0.72 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.82 | 2.00 | 1.85 | 1.84 | 1.67 | 2.00 | 1.85 |
| 2013 | 0.09 | 1.55 | 1.38 | 1.61 | 1.41 | 1.55 | 1.38 |
| 2014 | 1.32 | 1.24 | 1.09 | 1.52 | 1.35 | 1.24 | 1.09 |
| 2015 | 0.56 | 1.58 | 1.41 | 1.56 | 1.38 | 1.58 | 1.41 |
| 2016 | -0.13 | -1.85 | -2.02 | -1.55 | -1.73 | -1.85 | -2.02 |
| 2017 | 0.15 | -0.92 | -1.07 | -1.14 | -1.32 | -0.92 | -1.07 |
| 2018 | 1.94 | 2.53 | 2.38 | 2.34 | 2.17 | 2.53 | 2.38 |
| 2019 | 0.53 | 0.77 | 0.60 | 0.70 | 0.52 | 0.77 | 0.60 |
| 2020 | 1.08 | 2.28 | 2.14 | 2.14 | 1.96 | 2.28 | 2.14 |
| 2021 | 1.69 | 1.38 | 1.23 | 1.39 | 1.22 | 1.38 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.14

- Top 1% of name-days: 7% of the gross P&L (13% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 5.63% against 5.26%).
- Against the market: long side 3.53% a year (Sharpe 0.54), short side 1.67% (Sharpe 0.27; positive = its names lagged the market); long share 68%. Raw: long 11.39%, short -6.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.74% | 0.58 | 0.41 |
| mid | 23% | 1.19% | 0.41 | 0.35 |
| high | 44% | 2.33% | 1.00 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.399% | 7.6% | 223 |
| CRM@2004-06-23 | CRM | 0.279% | 5.3% | 1203 |
| ISIS@2004-01-02 | IONS | 0.240% | 4.6% | 2037 |
| TSRO@2012-06-28 |  | -0.235% | -4.5% | 1407 |
| HTI@2004-11-01 | HALO | 0.228% | 4.3% | 2001 |
| SGEN@2004-01-02 | SGEN | 0.201% | 3.8% | 2476 |
| PCRX@2011-02-03 | PCRX | -0.196% | -3.7% | 1329 |
| AVAN@2008-04-07 | CLDX | 0.195% | 3.7% | 921 |
| BSX@2004-01-02 | BSX | -0.194% | -3.7% | 1032 |
| FOLD@2007-05-31 | FOLD | -0.192% | -3.6% | 1783 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00838 | 199.7% | 1.6743% | 3.2% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.03021 | 54.5% | -1.6448% | -3.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00825 | 168.1% | -1.3874% | -2.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01033 | 130.4% | 1.3475% | 2.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01299 | 97.6% | -1.2680% | -2.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00736 | 170.8% | -1.2565% | -2.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00503 | 230.9% | 1.1625% | 2.2% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.01143 | 92.4% | 1.0562% | 2.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00938 | 108.0% | -1.0135% | -1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00690 | 145.0% | -1.0008% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.10

- Top 1% of name-days: -0% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.29 (return a year 5.67% against 5.33%).
- Against the market: long side 3.75% a year (Sharpe 0.56), short side 1.51% (Sharpe 0.23; positive = its names lagged the market); long share 71%. Raw: long 11.61%, short -6.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.81% | 0.57 | 0.41 |
| mid | 22% | 1.18% | 0.39 | 0.35 |
| high | 44% | 2.33% | 0.94 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.384% | 7.2% | 137 |
| CRM@2004-06-23 | CRM | 0.289% | 5.4% | 1043 |
| TSRO@2012-06-28 |  | -0.251% | -4.7% | 1407 |
| HTI@2004-11-01 | HALO | 0.237% | 4.5% | 1748 |
| SGEN@2004-01-02 | SGEN | 0.227% | 4.3% | 2412 |
| STRP@2013-08-01 |  | -0.213% | -4.0% | 557 |
| FOLD@2007-05-31 | FOLD | -0.209% | -3.9% | 1783 |
| ITMN@2004-01-02 |  | -0.196% | -3.7% | 630 |
| VRTX@2004-01-02 | VRTX | 0.195% | 3.7% | 1109 |
| ONCE@2015-01-30 |  | -0.193% | -3.6% | 947 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.03453 | 54.5% | -1.8801% | -3.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00933 | 199.7% | 1.8641% | 3.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01202 | 130.4% | 1.5683% | 2.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01605 | 97.6% | -1.5665% | -2.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00834 | 170.8% | -1.4247% | -2.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00779 | 168.1% | -1.3095% | -2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00512 | 230.9% | 1.1813% | 2.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00953 | 120.1% | -1.1447% | -2.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01230 | -92.8% | 1.1410% | 2.1% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.01004 | 108.0% | -1.0846% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.72 | 0.58 | 1.52 |

## Trials

Trials in this window, every evaluation counted: **30,004**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
