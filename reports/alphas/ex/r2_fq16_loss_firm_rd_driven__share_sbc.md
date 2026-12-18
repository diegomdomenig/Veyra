# r2_fq16_loss_firm_rd_driven__share_sbc

Loss firms: (R&D + stock pay) / |operating income|, capped at 3.

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.93 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.08 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 13% / 19% |
| rank IC (1 session ahead), mean | 0.0078 |
| IC information ratio, annualised | 1.55 |
| IC t-stat (Newey-West, 10 lags) | 4.76 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | 0.0076 / 4.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.80 |
| Sharpe, net, traded one session later | 0.82 |
| Sharpe, net of the cost model ($100M) | 0.33 |
| annual return, net of 5 bps | 3.65% |
| daily turnover | 3.6% |
| cost-model cost a year | 2.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.92% / 1.36% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.81 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.87 | 0.71 |
| residual Sharpe after momentum and reversal | 0.93 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 0.92 |
| rank IC x 100 | 0.78 | 1.06 |
| IC t-stat | 4.76 | 5.56 |
| P&L t-stat, gross, unsmoothed | 2.63 | 2.15 |
| Sharpe, gross, best-net half-life | 0.96 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.80 | 0.69 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.96 | **0.93** | 0.33 | -0.07 | 0.11 |
| unsmoothed (h0) | 0.87 | 0.83 | 0.31 | -0.06 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.18 | 0.05 | 0.01 | 0.01 | -0.05 | 0.27 | 0.06 | 0.28 | 0.06 | -0.27 | -0.33 | -0.11 | -0.28 | 0.27 | 0.25 | 0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.69 | 0.87 | 3.40% | 0.60% | 4.8% |
| 2 | 0.71 | 0.87 | 3.48% | 0.53% | 4.2% |
| 5 | 0.71 | 0.86 | 3.44% | 0.51% | 4.0% |
| 10 | 0.70 | 0.85 | 3.39% | 0.49% | 3.9% |
| 20 | 0.68 | 0.84 | 3.26% | 0.48% | 3.8% |
| 40 | 0.80 | 0.95 | 3.71% | 0.46% | 3.7% |
| 60 | 0.80 | 0.96 | 3.65% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.78 | 0.77 | 0.77 | 0.75 | 0.76 | 0.75 | 0.74 | 0.75 | 0.71 | 0.70 | 0.70 | 0.70 | 0.70 | 0.68 | 0.70 | 0.69 | 0.70 | 0.70 | 0.73 | 0.70 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.01 | 1.31 | 1.17 | 1.39 | 1.22 | 1.31 | 1.17 |
| 2013 | 0.09 | 1.38 | 1.19 | 0.93 | 0.71 | 1.38 | 1.19 |
| 2014 | 1.22 | 1.41 | 1.24 | 1.71 | 1.54 | 1.41 | 1.24 |
| 2015 | 0.33 | 2.04 | 1.86 | 1.59 | 1.40 | 2.04 | 1.86 |
| 2016 | -0.09 | -1.25 | -1.40 | -1.02 | -1.18 | -1.25 | -1.40 |
| 2017 | 0.48 | -0.49 | -0.65 | -0.69 | -0.86 | -0.49 | -0.65 |
| 2018 | 1.79 | 1.99 | 1.84 | 1.74 | 1.57 | 1.99 | 1.84 |
| 2019 | 0.26 | 0.08 | -0.08 | -0.08 | -0.27 | 0.08 | -0.08 |
| 2020 | 1.34 | 2.05 | 1.92 | 2.01 | 1.84 | 2.05 | 1.92 |
| 2021 | 1.42 | 0.82 | 0.67 | 0.81 | 0.64 | 0.82 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.96

- Top 1% of name-days: 7% of the gross P&L (13% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 4.63% against 4.35%).
- Against the market: long side 2.92% a year (Sharpe 0.53), short side 1.36% (Sharpe 0.26; positive = its names lagged the market); long share 68%. Raw: long 10.78%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 1.34% | 0.49 | 0.41 |
| mid | 32% | 1.39% | 0.55 | 0.34 |
| high | 37% | 1.61% | 0.72 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.270% | -6.2% | 557 |
| REGN@2004-01-02 | REGN | 0.254% | 5.8% | 263 |
| CRM@2004-06-23 | CRM | 0.238% | 5.5% | 1283 |
| ISIS@2004-01-02 | IONS | 0.213% | 4.9% | 2117 |
| AVAN@2008-04-07 | CLDX | 0.205% | 4.7% | 921 |
| BSX@2004-01-02 | BSX | -0.201% | -4.6% | 1152 |
| FLGT@2016-09-29 | FLGT | 0.200% | 4.6% | 208 |
| TSLA@2010-06-29 | TSLA | 0.191% | 4.4% | 2003 |
| TSRO@2012-06-28 |  | -0.189% | -4.3% | 1407 |
| HTI@2004-11-01 | HALO | 0.187% | 4.3% | 2121 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.02309 | 54.5% | -1.2571% | -2.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00958 | 130.4% | 1.2499% | 2.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00721 | 151.2% | -1.0904% | -2.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01000 | 97.6% | -0.9767% | -2.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01027 | -92.8% | 0.9529% | 2.2% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00642 | 145.0% | -0.9305% | -2.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.01051 | 87.0% | 0.9143% | 2.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00950 | 92.4% | 0.8784% | 2.0% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.01681 | -49.8% | -0.8365% | -1.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00471 | 170.8% | -0.8051% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.87

- Top 1% of name-days: -8% of the gross P&L (13% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 4.61% against 4.25%).
- Against the market: long side 3.05% a year (Sharpe 0.52), short side 1.12% (Sharpe 0.19; positive = its names lagged the market); long share 73%. Raw: long 10.92%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 1.62% | 0.53 | 0.41 |
| mid | 29% | 1.25% | 0.44 | 0.34 |
| high | 32% | 1.38% | 0.57 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.412% | -9.7% | 557 |
| REGN@2004-01-02 | REGN | 0.257% | 6.1% | 137 |
| CRM@2004-06-23 | CRM | 0.250% | 5.9% | 1043 |
| TIVO@2004-01-02 | TIVO | 0.214% | 5.0% | 228 |
| SGEN@2004-01-02 | SGEN | 0.203% | 4.8% | 2412 |
| TSRO@2012-06-28 |  | -0.202% | -4.8% | 1407 |
| DYAX@2004-01-02 |  | 0.196% | 4.6% | 544 |
| BSX@2004-01-02 | BSX | -0.186% | -4.4% | 792 |
| HTI@2004-11-01 | HALO | 0.186% | 4.4% | 1748 |
| FOLD@2007-05-31 | FOLD | -0.172% | -4.0% | 1783 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.01222 | 151.2% | -1.8479% | -4.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01218 | 130.4% | 1.5885% | 3.7% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.02837 | 54.5% | -1.5447% | -3.6% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.01250 | 92.4% | 1.1553% | 2.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01236 | -92.8% | 1.1461% | 2.7% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00643 | 170.8% | -1.0980% | -2.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01077 | 97.6% | -1.0516% | -2.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00652 | 145.0% | -0.9451% | -2.2% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.01886 | -49.8% | -0.9384% | -2.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00768 | 120.1% | -0.9228% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.61 | 1.67 |

## Trials

Trials in this window, every evaluation counted: **29,626**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
