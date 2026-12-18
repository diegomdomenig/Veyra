# r2_fq16_loss_firm_rd_driven__sbc

As the main score with stock pay also added back (variant b).

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.99 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.23 / 1.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 14% / 16% |
| rank IC (1 session ahead), mean | 0.0079 |
| IC information ratio, annualised | 1.68 |
| IC t-stat (Newey-West, 10 lags) | 4.95 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0087 / 5.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.89 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.84 |
| Sharpe, net, traded one session later | 0.83 |
| Sharpe, net of the cost model ($100M) | 0.34 |
| annual return, net of 5 bps | 4.06% |
| daily turnover | 3.7% |
| cost-model cost a year | 2.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.58% / 1.11% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.89 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.96 | 0.84 |
| residual Sharpe after momentum and reversal | 0.99 | 1.00 |
| Sharpe, gross, returns clipped at ±30% | 1.23 | 1.12 |
| rank IC x 100 | 0.79 | 1.10 |
| IC t-stat | 4.95 | 5.89 |
| P&L t-stat, gross, unsmoothed | 2.89 | 2.50 |
| Sharpe, gross, best-net half-life | 0.99 | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.84 | 0.77 |
| best-net half-life | 40 | 40 |
| style R² | 0.12 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.99 | **0.99** | 0.21 | -0.08 | 0.04 |
| unsmoothed (h0) | 0.96 | 0.94 | 0.20 | -0.07 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.11 | -0.02 | 0.02 | 0.00 | -0.08 | 0.15 | 0.06 | 0.17 | 0.06 | -0.19 | -0.21 | -0.02 | -0.14 | 0.18 | 0.12 | 0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.79 | 0.96 | 4.01% | 0.59% | 4.7% |
| 2 | 0.81 | 0.97 | 4.10% | 0.53% | 4.2% |
| 5 | 0.79 | 0.94 | 3.96% | 0.51% | 4.0% |
| 10 | 0.76 | 0.91 | 3.81% | 0.49% | 3.9% |
| 20 | 0.76 | 0.91 | 3.77% | 0.48% | 3.8% |
| 40 | 0.84 | 0.99 | 4.06% | 0.47% | 3.7% |
| 60 | 0.81 | 0.96 | 3.84% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.79 | 0.77 | 0.79 | 0.77 | 0.76 | 0.75 | 0.74 | 0.73 | 0.71 | 0.70 | 0.71 | 0.70 | 0.71 | 0.66 | 0.67 | 0.66 | 0.69 | 0.69 | 0.72 | 0.70 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 1.78 | 1.64 | 1.48 | 1.33 | 1.78 | 1.64 |
| 2013 | -0.02 | 1.58 | 1.42 | 1.54 | 1.36 | 1.58 | 1.42 |
| 2014 | 1.28 | 0.92 | 0.77 | 1.12 | 0.96 | 0.92 | 0.77 |
| 2015 | 0.31 | 0.82 | 0.66 | 0.96 | 0.79 | 0.82 | 0.66 |
| 2016 | -0.29 | -1.88 | -2.05 | -1.40 | -1.57 | -1.88 | -2.05 |
| 2017 | 0.40 | -0.71 | -0.86 | -0.58 | -0.75 | -0.71 | -0.86 |
| 2018 | 2.04 | 2.02 | 1.87 | 1.82 | 1.65 | 2.02 | 1.87 |
| 2019 | 0.58 | 0.42 | 0.26 | 0.40 | 0.23 | 0.42 | 0.26 |
| 2020 | 1.23 | 2.68 | 2.53 | 2.43 | 2.26 | 2.68 | 2.53 |
| 2021 | 1.79 | 1.48 | 1.33 | 1.27 | 1.11 | 1.48 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.99

- Top 1% of name-days: 12% of the gross P&L (14% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 1.23 (return a year 5.26% against 4.78%).
- Against the market: long side 3.58% a year (Sharpe 0.50), short side 1.11% (Sharpe 0.16; positive = its names lagged the market); long share 76%. Raw: long 11.45%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 1.48% | 0.47 | 0.40 |
| mid | 27% | 1.30% | 0.42 | 0.37 |
| high | 42% | 2.00% | 0.80 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.465% | 9.7% | 223 |
| ISIS@2004-01-02 | IONS | 0.277% | 5.8% | 2037 |
| HTI@2004-11-01 | HALO | 0.266% | 5.6% | 2001 |
| ITMN@2004-01-02 |  | -0.262% | -5.5% | 630 |
| SGEN@2004-01-02 | SGEN | 0.241% | 5.0% | 2476 |
| AXSM@2015-11-19 | AXSM | 0.240% | 5.0% | 695 |
| HGSI@2004-01-02 |  | -0.235% | -4.9% | 130 |
| VRTX@2004-01-02 | VRTX | 0.233% | 4.9% | 1349 |
| TSRO@2012-06-28 |  | -0.220% | -4.6% | 1407 |
| PCRX@2011-02-03 | PCRX | -0.219% | -4.6% | 1329 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.02566 | 97.6% | -2.5053% | -5.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01245 | 199.7% | 2.4862% | 5.2% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.03461 | 54.5% | -1.8848% | -3.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.01014 | 170.8% | -1.7315% | -3.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01216 | 130.4% | 1.5858% | 3.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00674 | 230.9% | 1.5561% | 3.3% |  |
| 2012-02-08 | IMA@2004-01-02 | ALR | -0.12030 | 8.6% | -1.0401% | -2.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01103 | -92.8% | 1.0233% | 2.1% | yes |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.02023 | -49.8% | -1.0066% | -2.1% |  |
| 2012-03-20 | TRGT@2006-04-12 | TRGT | 0.03302 | -30.0% | -0.9893% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.96

- Top 1% of name-days: 2% of the gross P&L (13% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 5.14% against 4.85%).
- Against the market: long side 3.89% a year (Sharpe 0.53), short side 0.87% (Sharpe 0.12; positive = its names lagged the market); long share 82%. Raw: long 11.76%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 1.98% | 0.60 | 0.41 |
| mid | 24% | 1.17% | 0.36 | 0.37 |
| high | 35% | 1.71% | 0.64 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.451% | 9.3% | 137 |
| ITMN@2004-01-02 |  | -0.273% | -5.6% | 630 |
| HTI@2004-11-01 | HALO | 0.268% | 5.5% | 1748 |
| SGEN@2004-01-02 | SGEN | 0.266% | 5.5% | 2412 |
| VRTX@2004-01-02 | VRTX | 0.264% | 5.4% | 1109 |
| HGSI@2004-01-02 |  | -0.255% | -5.3% | 130 |
| STRP@2013-08-01 |  | -0.235% | -4.8% | 557 |
| TSRO@2012-06-28 |  | -0.233% | -4.8% | 1407 |
| ISIS@2004-01-02 | IONS | 0.216% | 4.4% | 1798 |
| NVAX@2004-01-02 | NVAX | 0.214% | 4.4% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.02829 | 97.6% | -2.7615% | -5.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01368 | 199.7% | 2.7315% | 5.6% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.03615 | 54.5% | -1.9682% | -4.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.01137 | 170.8% | -1.9411% | -4.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01377 | 130.4% | 1.7962% | 3.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00689 | 230.9% | 1.5907% | 3.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01392 | -92.8% | 1.2912% | 2.7% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.01269 | 92.4% | 1.1726% | 2.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00722 | 151.2% | -1.0914% | -2.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.01134 | 95.9% | 1.0875% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.75 | 0.52 | 1.51 |

## Trials

Trials in this window, every evaluation counted: **51,074**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
