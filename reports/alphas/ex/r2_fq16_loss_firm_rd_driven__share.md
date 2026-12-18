# r2_fq16_loss_firm_rd_driven__share

Loss firms: R&D / |operating income|, the share of the loss that is R&D, capped at 3 (scale-free).

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.03** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.01 / 1.00 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.17 / 1.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2% / 14% / 4% |
| rank IC (1 session ahead), mean | 0.0076 |
| IC information ratio, annualised | 1.51 |
| IC t-stat (Newey-West, 10 lags) | 4.45 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 35% |
| event IC (scored names only), mean / t-stat | 0.0061 / 3.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.02 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.88 |
| Sharpe, net, traded one session later | 0.88 |
| Sharpe, net of the cost model ($100M) | 0.35 |
| annual return, net of 5 bps | 4.37% |
| daily turnover | 4.1% |
| cost-model cost a year | 3.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.56% / 1.50% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.03 | 0.87 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.03 | 0.87 |
| residual Sharpe after momentum and reversal | 1.01 | 0.98 |
| Sharpe, gross, returns clipped at ±30% | 1.17 | 0.98 |
| rank IC x 100 | 0.76 | 0.93 |
| IC t-stat | 4.45 | 4.74 |
| P&L t-stat, gross, unsmoothed | 3.02 | 2.57 |
| Sharpe, gross, best-net half-life | 1.03 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.88 | 0.75 |
| best-net half-life | 2 | 5 |
| style R² | 0.20 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.03 | **1.01** | 0.32 | -0.06 | 0.09 |
| unsmoothed (h0) | 1.03 | 1.00 | 0.32 | -0.06 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.14 | 0.07 | 0.00 | 0.00 | -0.07 | 0.24 | 0.06 | 0.27 | 0.03 | -0.23 | -0.29 | -0.14 | -0.23 | 0.25 | 0.20 | 1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.87 | 1.03 | 4.32% | 0.56% | 4.5% |
| 2 | 0.88 | 1.03 | 4.37% | 0.51% | 4.1% |
| 5 | 0.85 | 1.00 | 4.24% | 0.50% | 3.9% |
| 10 | 0.80 | 0.95 | 3.95% | 0.49% | 3.9% |
| 20 | 0.77 | 0.92 | 3.75% | 0.48% | 3.8% |
| 40 | 0.85 | 1.00 | 4.09% | 0.46% | 3.6% |
| 60 | 0.82 | 0.96 | 3.83% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.76 | 0.76 | 0.77 | 0.75 | 0.75 | 0.75 | 0.73 | 0.72 | 0.70 | 0.70 | 0.70 | 0.69 | 0.66 | 0.66 | 0.68 | 0.67 | 0.68 | 0.67 | 0.70 | 0.69 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.23 | 2.18 | 2.03 | 2.18 | 2.02 | 2.18 | 2.03 |
| 2013 | -0.19 | 1.35 | 1.18 | 1.40 | 1.21 | 1.35 | 1.18 |
| 2014 | 0.95 | 0.92 | 0.77 | 0.74 | 0.57 | 0.92 | 0.77 |
| 2015 | 0.45 | 1.99 | 1.82 | 2.00 | 1.82 | 1.99 | 1.82 |
| 2016 | -0.08 | -1.45 | -1.60 | -1.37 | -1.53 | -1.45 | -1.60 |
| 2017 | 0.50 | -0.30 | -0.46 | -0.38 | -0.54 | -0.30 | -0.46 |
| 2018 | 1.88 | 2.04 | 1.89 | 2.13 | 1.97 | 2.04 | 1.89 |
| 2019 | 0.25 | -0.18 | -0.35 | -0.02 | -0.20 | -0.18 | -0.35 |
| 2020 | 1.25 | 2.17 | 2.03 | 2.15 | 1.99 | 2.17 | 2.03 |
| 2021 | 1.41 | 0.92 | 0.77 | 0.87 | 0.70 | 0.92 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.03

- Top 1% of name-days: -2% of the gross P&L (14% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 5.46% against 5.13%).
- Against the market: long side 3.56% a year (Sharpe 0.56), short side 1.50% (Sharpe 0.27; positive = its names lagged the market); long share 70%. Raw: long 11.42%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.69% | 0.54 | 0.42 |
| mid | 15% | 0.80% | 0.27 | 0.34 |
| high | 52% | 2.65% | 1.04 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRM@2004-06-23 | CRM | 0.378% | 7.4% | 1051 |
| REGN@2004-01-02 | REGN | 0.298% | 5.8% | 145 |
| TQNT@2004-01-02 | TQNT | -0.250% | -4.9% | 500 |
| TSRO@2012-06-28 |  | -0.211% | -4.1% | 1407 |
| BSX@2004-01-02 | BSX | -0.204% | -4.0% | 804 |
| FOLD@2007-05-31 | FOLD | -0.198% | -3.9% | 1783 |
| AVAN@2008-04-07 | CLDX | 0.198% | 3.9% | 907 |
| ARBA@2004-01-02 | ARBA | 0.197% | 3.8% | 155 |
| ONCE@2015-01-30 |  | -0.189% | -3.7% | 951 |
| HTI@2004-11-01 | HALO | 0.188% | 3.7% | 1764 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01487 | 97.6% | -1.4517% | -2.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01025 | 130.4% | 1.3374% | 2.6% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | 0.03293 | 39.7% | 1.3085% | 2.6% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.02377 | 54.5% | -1.2944% | -2.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00919 | 120.1% | -1.1038% | -2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00757 | 145.0% | -1.0972% | -2.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01019 | -92.8% | 0.9454% | 1.8% | yes |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.01893 | -49.8% | -0.9421% | -1.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00993 | 92.4% | 0.9178% | 1.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00848 | 108.0% | -0.9159% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.03

- Top 1% of name-days: 1% of the gross P&L (14% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 5.43% against 5.14%).
- Against the market: long side 3.67% a year (Sharpe 0.57), short side 1.40% (Sharpe 0.25; positive = its names lagged the market); long share 72%. Raw: long 11.53%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.62% | 0.52 | 0.42 |
| mid | 18% | 0.94% | 0.32 | 0.34 |
| high | 50% | 2.58% | 1.02 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRM@2004-06-23 | CRM | 0.377% | 7.3% | 1043 |
| REGN@2004-01-02 | REGN | 0.315% | 6.1% | 137 |
| TQNT@2004-01-02 | TQNT | -0.231% | -4.5% | 496 |
| TSRO@2012-06-28 |  | -0.213% | -4.1% | 1407 |
| BSX@2004-01-02 | BSX | -0.205% | -4.0% | 792 |
| FOLD@2007-05-31 | FOLD | -0.203% | -4.0% | 1783 |
| TIVO@2004-01-02 | TIVO | 0.198% | 3.9% | 228 |
| ARBA@2004-01-02 | ARBA | 0.196% | 3.8% | 151 |
| ONCE@2015-01-30 |  | -0.196% | -3.8% | 947 |
| SGEN@2004-01-02 | SGEN | 0.188% | 3.7% | 2412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01488 | 97.6% | -1.4529% | -2.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01040 | 130.4% | 1.3562% | 2.6% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | 0.03312 | 39.7% | 1.3159% | 2.6% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.02373 | 54.5% | -1.2919% | -2.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00924 | 120.1% | -1.1097% | -2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00759 | 145.0% | -1.0999% | -2.1% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.01916 | -49.8% | -0.9533% | -1.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01027 | -92.8% | 0.9525% | 1.9% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00850 | 108.0% | -0.9181% | -1.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00944 | 95.9% | 0.9056% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.55 | 1.79 |

## Trials

Trials in this window, every evaluation counted: **29,164**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
