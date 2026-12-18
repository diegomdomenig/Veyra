# r2_fq16_loss_firm_rd_driven__resid_oi

Main score residualised on operating income / average assets among loss firms: R&D at the same loss size.

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.03 / 1.00 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.21 / 1.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 8% / 13% / 13% |
| rank IC (1 session ahead), mean | 0.0076 |
| IC information ratio, annualised | 1.49 |
| IC t-stat (Newey-West, 10 lags) | 4.23 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0084 / 4.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.98 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.90 |
| Sharpe, net, traded one session later | 0.91 |
| Sharpe, net of the cost model ($100M) | 0.35 |
| annual return, net of 5 bps | 4.68% |
| daily turnover | 4.2% |
| cost-model cost a year | 3.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.73% / 1.64% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.97 |
| best-gross half-life | 2 | 40 |
| Sharpe, gross, unsmoothed | 1.03 | 0.93 |
| residual Sharpe after momentum and reversal | 1.03 | 1.07 |
| Sharpe, gross, returns clipped at ±30% | 1.21 | 1.13 |
| rank IC x 100 | 0.76 | 0.99 |
| IC t-stat | 4.23 | 4.95 |
| P&L t-stat, gross, unsmoothed | 2.98 | 2.71 |
| Sharpe, gross, best-net half-life | 1.05 | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.90 | 0.85 |
| best-net half-life | 2 | 40 |
| style R² | 0.16 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.05 | **1.03** | 0.31 | -0.06 | 0.08 |
| unsmoothed (h0) | 1.03 | 1.00 | 0.31 | -0.06 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.10 | 0.05 | 0.02 | -0.01 | -0.07 | 0.23 | 0.05 | 0.24 | 0.04 | -0.21 | -0.25 | -0.11 | -0.19 | 0.22 | 0.16 | 1.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.86 | 1.03 | 4.49% | 0.62% | 4.9% |
| 2 | 0.90 | 1.05 | 4.68% | 0.53% | 4.2% |
| 5 | 0.88 | 1.02 | 4.53% | 0.51% | 4.0% |
| 10 | 0.85 | 1.00 | 4.38% | 0.49% | 3.9% |
| 20 | 0.84 | 0.99 | 4.28% | 0.48% | 3.8% |
| 40 | 0.90 | 1.04 | 4.50% | 0.46% | 3.7% |
| 60 | 0.86 | 1.00 | 4.24% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.76 | 0.75 | 0.78 | 0.76 | 0.76 | 0.74 | 0.72 | 0.71 | 0.69 | 0.67 | 0.66 | 0.66 | 0.66 | 0.63 | 0.64 | 0.63 | 0.64 | 0.63 | 0.65 | 0.64 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 1.35 | 1.19 | 1.25 | 1.08 | 1.35 | 1.19 |
| 2013 | 0.14 | 1.57 | 1.40 | 1.55 | 1.35 | 1.57 | 1.40 |
| 2014 | 0.99 | 1.46 | 1.31 | 1.28 | 1.11 | 1.46 | 1.31 |
| 2015 | 0.55 | 1.70 | 1.54 | 1.69 | 1.52 | 1.70 | 1.54 |
| 2016 | -0.38 | -1.69 | -1.84 | -1.63 | -1.80 | -1.69 | -1.84 |
| 2017 | 0.28 | -0.81 | -0.97 | -0.77 | -0.94 | -0.81 | -0.97 |
| 2018 | 2.09 | 2.49 | 2.35 | 2.54 | 2.38 | 2.49 | 2.35 |
| 2019 | 0.68 | 0.52 | 0.35 | 0.57 | 0.39 | 0.52 | 0.35 |
| 2020 | 1.25 | 2.60 | 2.46 | 2.54 | 2.38 | 2.60 | 2.46 |
| 2021 | 1.58 | 0.83 | 0.69 | 0.81 | 0.66 | 0.83 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.05

- Top 1% of name-days: 8% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 5.71% against 5.46%).
- Against the market: long side 3.73% a year (Sharpe 0.50), short side 1.64% (Sharpe 0.24; positive = its names lagged the market); long share 70%. Raw: long 11.61%, short -6.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.78% | 0.54 | 0.41 |
| mid | 23% | 1.28% | 0.40 | 0.36 |
| high | 44% | 2.39% | 0.90 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.391% | 7.2% | 145 |
| VRTX@2004-01-02 | VRTX | 0.264% | 4.8% | 1121 |
| HTI@2004-11-01 | HALO | 0.242% | 4.4% | 1764 |
| SGEN@2004-01-02 | SGEN | 0.240% | 4.4% | 2416 |
| ONCE@2015-01-30 |  | -0.234% | -4.3% | 951 |
| BVSN@2004-01-02 | BVSN | -0.221% | -4.0% | 225 |
| CRM@2004-06-23 | CRM | 0.207% | 3.8% | 1051 |
| FOLD@2007-05-31 | FOLD | -0.205% | -3.8% | 1783 |
| NKTR@2004-01-02 | NKTR | 0.204% | 3.7% | 2235 |
| ITMN@2004-01-02 |  | -0.201% | -3.7% | 630 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01171 | 199.7% | 2.3386% | 4.3% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.03896 | 54.5% | -2.1216% | -3.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.02135 | 97.6% | -2.0848% | -3.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00776 | 230.9% | 1.7927% | 3.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00995 | 170.8% | -1.6988% | -3.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.01184 | 120.1% | -1.4214% | -2.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00894 | 145.0% | -1.2954% | -2.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00983 | 130.4% | 1.2819% | 2.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01286 | -92.8% | 1.1929% | 2.2% | yes |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.01153 | 95.9% | 1.1063% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.03

- Top 1% of name-days: 4% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 5.59% against 5.36%).
- Against the market: long side 3.80% a year (Sharpe 0.51), short side 1.48% (Sharpe 0.22; positive = its names lagged the market); long share 72%. Raw: long 11.67%, short -6.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.75% | 0.52 | 0.41 |
| mid | 25% | 1.32% | 0.41 | 0.36 |
| high | 43% | 2.30% | 0.86 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.420% | 7.8% | 137 |
| VRTX@2004-01-02 | VRTX | 0.256% | 4.8% | 1109 |
| ONCE@2015-01-30 |  | -0.243% | -4.5% | 947 |
| SGEN@2004-01-02 | SGEN | 0.240% | 4.5% | 2412 |
| HTI@2004-11-01 | HALO | 0.234% | 4.4% | 1748 |
| BVSN@2004-01-02 | BVSN | -0.216% | -4.0% | 225 |
| NKTR@2004-01-02 | NKTR | 0.213% | 4.0% | 2223 |
| FOLD@2007-05-31 | FOLD | -0.209% | -3.9% | 1783 |
| ITMN@2004-01-02 |  | -0.204% | -3.8% | 630 |
| AMLN@2004-01-02 |  | -0.202% | -3.8% | 134 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01192 | 199.7% | 2.3812% | 4.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.02165 | 97.6% | -2.1132% | -3.9% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.03879 | 54.5% | -2.1123% | -3.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00772 | 230.9% | 1.7825% | 3.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.01039 | 170.8% | -1.7744% | -3.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.01202 | 120.1% | -1.4440% | -2.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00890 | 145.0% | -1.2900% | -2.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00988 | 130.4% | 1.2885% | 2.4% |  |
| 2012-02-15 | ALNY@2004-05-28 | ALNY | 0.08649 | 14.3% | 1.2367% | 2.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01275 | -92.8% | 1.1827% | 2.2% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.58 | 1.63 |

## Trials

Trials in this window, every evaluation counted: **50,906**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
