# r2_fq16_loss_firm_rd_driven__tag

Loss firms: +1 where R&D is tagged, -1 where not (does the firm do research at all?).

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.67 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.81 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -61% / 18% / -40% |
| rank IC (1 session ahead), mean | 0.0070 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.85 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0076 / 3.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.23 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.63 |
| Sharpe, net, traded one session later | 0.63 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 3.84% |
| daily turnover | 4.3% |
| cost-model cost a year | 3.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.28% / 3.31% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.69 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.73 | 0.64 |
| residual Sharpe after momentum and reversal | 0.67 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.70 |
| rank IC x 100 | 0.70 | 0.88 |
| IC t-stat | 2.85 | 2.98 |
| P&L t-stat, gross, unsmoothed | 2.23 | 1.99 |
| Sharpe, gross, best-net half-life | 0.76 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 | 0.59 |
| best-net half-life | 2 | 5 |
| style R² | 0.25 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.76 | **0.67** | 0.48 | -0.00 | 0.13 |
| unsmoothed (h0) | 0.73 | 0.64 | 0.49 | 0.00 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.12 | 0.18 | -0.01 | -0.05 | 0.03 | 0.32 | 0.01 | 0.32 | -0.02 | -0.27 | -0.32 | -0.27 | -0.27 | 0.26 | 0.25 | 0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.59 | 0.73 | 3.66% | 0.60% | 4.7% |
| 2 | 0.63 | 0.76 | 3.84% | 0.55% | 4.3% |
| 5 | 0.62 | 0.75 | 3.78% | 0.53% | 4.2% |
| 10 | 0.59 | 0.72 | 3.57% | 0.52% | 4.1% |
| 20 | 0.56 | 0.69 | 3.32% | 0.51% | 4.0% |
| 40 | 0.57 | 0.69 | 3.28% | 0.49% | 3.9% |
| 60 | 0.51 | 0.64 | 2.88% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.70 | 0.70 | 0.68 | 0.68 | 0.69 | 0.66 | 0.67 | 0.66 | 0.67 | 0.65 | 0.68 | 0.67 | 0.67 | 0.65 | 0.68 | 0.67 | 0.66 | 0.61 | 0.63 | 0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.94 | 1.19 | 1.07 | 1.10 | 0.97 | 1.19 | 1.07 |
| 2013 | 0.59 | 2.45 | 2.29 | 2.46 | 2.30 | 2.45 | 2.29 |
| 2014 | 0.26 | 0.60 | 0.46 | 0.48 | 0.33 | 0.60 | 0.46 |
| 2015 | 1.48 | 1.90 | 1.76 | 1.89 | 1.74 | 1.90 | 1.76 |
| 2016 | -0.64 | -2.73 | -2.86 | -2.78 | -2.93 | -2.73 | -2.86 |
| 2017 | 1.21 | 0.34 | 0.20 | 0.27 | 0.12 | 0.34 | 0.20 |
| 2018 | 0.98 | 1.32 | 1.19 | 1.30 | 1.17 | 1.32 | 1.19 |
| 2019 | 0.30 | 0.27 | 0.13 | 0.42 | 0.28 | 0.27 | 0.13 |
| 2020 | 1.22 | 1.90 | 1.80 | 1.85 | 1.74 | 1.90 | 1.80 |
| 2021 | -0.20 | -0.24 | -0.38 | -0.23 | -0.38 | -0.24 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.76

- Top 1% of name-days: -61% of the gross P&L (18% of the absolute contributions); top 10 names: -40%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 4.72% against 4.64%).
- Against the market: long side 1.28% a year (Sharpe 0.20), short side 3.31% (Sharpe 0.55; positive = its names lagged the market); long share 28%. Raw: long 9.14%, short -4.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 1.08% | 0.30 | 0.42 |
| mid | 30% | 1.41% | 0.39 | 0.35 |
| high | 46% | 2.15% | 0.71 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FOLD@2007-05-31 | FOLD | -0.364% | -7.8% | 1783 |
| TSRO@2012-06-28 |  | -0.324% | -7.0% | 1407 |
| TQNT@2004-01-02 | TQNT | -0.320% | -6.9% | 500 |
| ONCE@2015-01-30 |  | -0.312% | -6.7% | 951 |
| ARWR@2004-09-03 | ARWR | -0.303% | -6.5% | 1102 |
| CRM@2004-06-23 | CRM | 0.267% | 5.8% | 1051 |
| BSX@2004-01-02 | BSX | -0.266% | -5.7% | 804 |
| AMED@2004-01-02 | AMED | -0.249% | -5.4% | 919 |
| ALNY@2004-05-28 | ALNY | 0.249% | 5.4% | 2517 |
| MXL@2010-03-24 | MXL | -0.245% | -5.3% | 1200 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.01333 | 145.0% | -1.9320% | -4.2% |  |
| 2012-02-27 | DNDN@2004-01-02 | DNDN | 0.09189 | -20.5% | -1.8860% | -4.1% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | 0.04728 | 39.7% | 1.8789% | 4.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.01564 | 120.1% | -1.8784% | -4.1% |  |
| 2012-05-08 | DNDN@2004-01-02 | DNDN | 0.05903 | -25.1% | -1.4847% | -3.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.01210 | 108.0% | -1.3065% | -2.8% |  |
| 2012-07-10 | MAKO@2008-02-14 | MAKO | 0.02915 | -43.1% | -1.2552% | -2.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.01392 | 87.7% | -1.2207% | -2.6% |  |
| 2013-07-01 | ONXX@2004-01-02 | ONXX | -0.02362 | 51.3% | -1.2111% | -2.6% |  |
| 2012-05-02 | CALX@2010-03-24 | CALX | 0.06662 | 17.4% | 1.1571% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.73

- Top 1% of name-days: -72% of the gross P&L (18% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 4.56% against 4.51%).
- Against the market: long side 1.29% a year (Sharpe 0.20), short side 3.17% (Sharpe 0.52; positive = its names lagged the market); long share 29%. Raw: long 9.14%, short -4.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.98% | 0.26 | 0.42 |
| mid | 34% | 1.51% | 0.42 | 0.35 |
| high | 45% | 2.02% | 0.66 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FOLD@2007-05-31 | FOLD | -0.369% | -8.2% | 1783 |
| ONCE@2015-01-30 |  | -0.325% | -7.2% | 947 |
| TSRO@2012-06-28 |  | -0.321% | -7.1% | 1407 |
| ARWR@2004-09-03 | ARWR | -0.304% | -6.7% | 1094 |
| TQNT@2004-01-02 | TQNT | -0.298% | -6.6% | 496 |
| BSX@2004-01-02 | BSX | -0.266% | -5.9% | 792 |
| CRM@2004-06-23 | CRM | 0.265% | 5.9% | 1043 |
| AMED@2004-01-02 | AMED | -0.252% | -5.6% | 907 |
| ALNY@2004-05-28 | ALNY | 0.249% | 5.5% | 2514 |
| TSLA@2010-06-29 | TSLA | 0.241% | 5.3% | 1710 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.01334 | 145.0% | -1.9337% | -4.3% |  |
| 2012-02-27 | DNDN@2004-01-02 | DNDN | 0.09288 | -20.5% | -1.9063% | -4.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.01568 | 120.1% | -1.8835% | -4.2% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | 0.04721 | 39.7% | 1.8760% | 4.2% |  |
| 2012-05-08 | DNDN@2004-01-02 | DNDN | 0.06182 | -25.1% | -1.5548% | -3.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.01211 | 108.0% | -1.3084% | -2.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.01464 | 87.7% | -1.2841% | -2.9% |  |
| 2012-07-10 | MAKO@2008-02-14 | MAKO | 0.02918 | -43.1% | -1.2569% | -2.8% |  |
| 2013-07-01 | ONXX@2004-01-02 | ONXX | -0.02312 | 51.3% | -1.1853% | -2.6% |  |
| 2012-05-02 | CALX@2010-03-24 | CALX | 0.06699 | 17.4% | 1.1635% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.72 | 1.52 |

## Trials

Trials in this window, every evaluation counted: **51,438**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
