# r2_fq16_loss_firm_rd_driven__share_c10

__share capped at 10 instead of 3 (plateau over the cap).

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.03** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.01 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.16 / 1.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 14% / 4% |
| rank IC (1 session ahead), mean | 0.0076 |
| IC information ratio, annualised | 1.51 |
| IC t-stat (Newey-West, 10 lags) | 4.44 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 35% |
| event IC (scored names only), mean / t-stat | 0.0062 / 3.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.02 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.87 |
| Sharpe, net, traded one session later | 0.88 |
| Sharpe, net of the cost model ($100M) | 0.34 |
| annual return, net of 5 bps | 4.36% |
| daily turnover | 4.1% |
| cost-model cost a year | 3.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.50% / 1.55% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.03 | 0.86 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 1.03 | 0.86 |
| residual Sharpe after momentum and reversal | 1.01 | 0.98 |
| Sharpe, gross, returns clipped at ±30% | 1.16 | 0.97 |
| rank IC x 100 | 0.76 | 0.93 |
| IC t-stat | 4.44 | 4.74 |
| P&L t-stat, gross, unsmoothed | 3.02 | 2.55 |
| Sharpe, gross, best-net half-life | 1.03 | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.88 | 0.74 |
| best-net half-life | 2 | 5 |
| style R² | 0.20 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.03 | **1.01** | 0.32 | -0.06 | 0.09 |
| unsmoothed (h0) | 1.03 | 1.01 | 0.32 | -0.06 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.14 | 0.07 | -0.00 | 0.00 | -0.07 | 0.24 | 0.06 | 0.27 | 0.04 | -0.23 | -0.29 | -0.14 | -0.23 | 0.25 | 0.20 | 1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.87 | 1.03 | 4.32% | 0.57% | 4.5% |
| 2 | 0.88 | 1.03 | 4.36% | 0.51% | 4.1% |
| 5 | 0.85 | 1.00 | 4.22% | 0.50% | 4.0% |
| 10 | 0.80 | 0.95 | 3.93% | 0.49% | 3.9% |
| 20 | 0.77 | 0.92 | 3.76% | 0.48% | 3.8% |
| 40 | 0.86 | 1.01 | 4.11% | 0.46% | 3.6% |
| 60 | 0.82 | 0.97 | 3.87% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.76 | 0.77 | 0.77 | 0.74 | 0.76 | 0.75 | 0.72 | 0.73 | 0.71 | 0.70 | 0.70 | 0.69 | 0.66 | 0.66 | 0.67 | 0.68 | 0.68 | 0.67 | 0.70 | 0.68 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.28 | 2.15 | 1.99 | 2.15 | 1.99 | 2.16 | 2.01 |
| 2013 | -0.23 | 1.41 | 1.21 | 1.41 | 1.21 | 1.35 | 1.17 |
| 2014 | 0.98 | 0.79 | 0.62 | 0.79 | 0.62 | 0.95 | 0.80 |
| 2015 | 0.47 | 1.99 | 1.82 | 1.99 | 1.82 | 1.99 | 1.82 |
| 2016 | -0.08 | -1.39 | -1.55 | -1.39 | -1.55 | -1.47 | -1.62 |
| 2017 | 0.49 | -0.45 | -0.62 | -0.45 | -0.62 | -0.36 | -0.52 |
| 2018 | 1.90 | 2.13 | 1.98 | 2.13 | 1.98 | 2.05 | 1.90 |
| 2019 | 0.24 | 0.03 | -0.15 | 0.03 | -0.15 | -0.13 | -0.30 |
| 2020 | 1.24 | 2.14 | 1.98 | 2.14 | 1.98 | 2.17 | 2.03 |
| 2021 | 1.41 | 0.86 | 0.70 | 0.86 | 0.70 | 0.92 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.03

- Top 1% of name-days: 2% of the gross P&L (14% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 5.42% against 5.14%).
- Against the market: long side 3.62% a year (Sharpe 0.57), short side 1.44% (Sharpe 0.26; positive = its names lagged the market); long share 72%. Raw: long 11.48%, short -6.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.65% | 0.53 | 0.42 |
| mid | 19% | 0.98% | 0.33 | 0.34 |
| high | 49% | 2.51% | 0.99 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRM@2004-06-23 | CRM | 0.368% | 7.2% | 1043 |
| REGN@2004-01-02 | REGN | 0.310% | 6.0% | 137 |
| TQNT@2004-01-02 | TQNT | -0.233% | -4.5% | 496 |
| TSRO@2012-06-28 |  | -0.211% | -4.1% | 1407 |
| BSX@2004-01-02 | BSX | -0.205% | -4.0% | 792 |
| FOLD@2007-05-31 | FOLD | -0.203% | -3.9% | 1783 |
| TIVO@2004-01-02 | TIVO | 0.201% | 3.9% | 228 |
| ARBA@2004-01-02 | ARBA | 0.196% | 3.8% | 151 |
| ONCE@2015-01-30 |  | -0.195% | -3.8% | 947 |
| DYAX@2004-01-02 |  | 0.192% | 3.7% | 544 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01475 | 97.6% | -1.4404% | -2.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01046 | 130.4% | 1.3645% | 2.7% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | 0.03232 | 39.7% | 1.2843% | 2.5% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.02350 | 54.5% | -1.2794% | -2.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00922 | 120.1% | -1.1069% | -2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00756 | 145.0% | -1.0960% | -2.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01040 | -92.8% | 0.9643% | 1.9% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.01000 | 92.4% | 0.9243% | 1.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00844 | 108.0% | -0.9115% | -1.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00948 | 95.9% | 0.9099% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.54 | 1.77 |

## Trials

Trials in this window, every evaluation counted: **30,074**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
