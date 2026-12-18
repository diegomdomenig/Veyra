# r2_ps31_ats_signed_move__1530_perp_fade

__1530_perp, small-trade side only: sum 2^-j z min(g, 0).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.09** |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.80 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.12 / 1.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 68% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.42 |
| IC t-stat (Newey-West, 10 lags) | 3.71 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 21% |
| event IC (scored names only), mean / t-stat | 0.0052 / 3.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.91 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.08 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -1.42 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 18.7% |
| cost-model cost a year | 6.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.57% / 0.59% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 0.77 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.02 | 0.57 |
| residual Sharpe after momentum and reversal | 0.80 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.79 |
| rank IC x 100 | 0.43 | 0.46 |
| IC t-stat | 3.71 | 3.35 |
| P&L t-stat, gross, unsmoothed | 2.91 | 1.89 |
| Sharpe, gross, best-net half-life | 0.73 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.06 |
| best-net half-life | 20 | 20 |
| style R² | 0.64 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.09 | **0.80** | 0.01 | 0.67 | 0.74 |
| unsmoothed (h0) | 1.02 | 0.67 | 0.02 | 0.41 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.36 | 0.12 | -0.09 | 0.04 | 0.31 | -0.31 | -0.66 | -0.04 | -0.27 | 0.14 | 0.26 | 0.13 | 0.15 | 0.01 | 0.64 | -1.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.81 | 1.02 | -7.20% | 9.56% | 75.9% |
| 2 | -1.08 | 1.09 | -3.14% | 6.05% | 48.0% |
| 5 | -0.50 | 1.03 | -1.50% | 4.30% | 34.1% |
| 10 | -0.21 | 0.96 | -0.63% | 3.20% | 25.4% |
| 20 | -0.15 | 0.73 | -0.45% | 2.36% | 18.7% |
| 40 | -0.24 | 0.43 | -0.72% | 1.76% | 14.0% |
| 60 | -0.31 | 0.25 | -0.97% | 1.51% | 12.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.05 | 0.01 | 0.04 | -0.06 | -0.01 | -0.01 | -0.05 | -0.14 | -0.13 | 0.02 | 0.11 | 0.11 | 0.00 | -0.08 | -0.05 | 0.05 | 0.10 | 0.09 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 2.05 | -2.36 | 1.44 | -5.82 | 1.21 | -0.21 |
| 2013 | 0.45 | 1.94 | -3.21 | 1.13 | -6.78 | 0.38 | -1.23 |
| 2014 | 0.46 | 0.16 | -2.70 | 0.22 | -4.89 | -0.73 | -1.64 |
| 2015 | 0.46 | 0.69 | -2.30 | 0.82 | -4.50 | -0.43 | -1.31 |
| 2016 | 0.42 | 1.45 | -1.73 | 2.19 | -2.73 | 1.91 | 0.68 |
| 2017 | 0.77 | 1.96 | -2.12 | 2.48 | -4.19 | 0.53 | -0.92 |
| 2018 | 0.62 | 2.89 | -0.97 | 3.08 | -2.91 | 0.41 | -1.07 |
| 2019 | -0.10 | -0.96 | -4.20 | -0.91 | -6.53 | 1.02 | -0.35 |
| 2020 | 0.70 | 2.05 | 1.08 | 1.35 | -0.41 | 1.84 | 1.41 |
| 2021 | 0.25 | 0.56 | -1.05 | 0.49 | -2.41 | 0.88 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.09

- Top 1% of name-days: 68% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 3.08% against 3.17%).
- Against the market: long side 2.00% a year (Sharpe 0.95), short side 1.17% (Sharpe 0.97; positive = its names lagged the market); long share 63%. Raw: long 9.87%, short -6.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 1.53% | 1.34 | 0.34 |
| mid | 32% | 1.01% | 0.79 | 0.34 |
| high | 20% | 0.63% | 0.50 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.050% | -1.6% | 2213 |
| PBYI@2012-10-19 | PBYI | 0.039% | 1.2% | 1936 |
| NAV@2004-01-02 |  | 0.031% | 1.0% | 2394 |
| SRNE@2013-10-25 | SRNE | -0.029% | -0.9% | 777 |
| SGMS@2004-01-02 | SGMS | -0.028% | -0.9% | 2517 |
| BTE@2006-03-27 | BTE | -0.027% | -0.9% | 958 |
| OSG@2004-01-02 | OSG | -0.027% | -0.9% | 210 |
| INSM@2004-01-02 | INSM | 0.027% | 0.8% | 2019 |
| RUTH@2005-08-09 | RUTH | 0.026% | 0.8% | 720 |
| GGC@2004-01-02 |  | -0.025% | -0.8% | 1175 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00125 | 295.4% | 0.3694% | 1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00141 | 146.0% | 0.2062% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00151 | 134.8% | -0.2037% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00154 | 130.4% | 0.2010% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00117 | 145.0% | 0.1690% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00126 | 124.5% | 0.1571% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00122 | 119.6% | 0.1461% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00127 | 109.7% | 0.1396% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00132 | 99.8% | 0.1313% | 0.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00190 | 67.9% | -0.1287% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.02

- Top 1% of name-days: 31% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 2.56% against 2.61%).
- Against the market: long side 1.46% a year (Sharpe 0.74), short side 1.14% (Sharpe 0.88; positive = its names lagged the market); long share 56%. Raw: long 9.35%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 1.91% | 1.76 | 0.33 |
| mid | 25% | 0.65% | 0.56 | 0.34 |
| high | 2% | 0.05% | 0.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.055% | -2.1% | 2213 |
| ATI@2004-01-02 | ATI | -0.034% | -1.3% | 2517 |
| OMER@2009-10-08 | OMER | -0.033% | -1.3% | 1706 |
| GGC@2004-01-02 |  | -0.032% | -1.2% | 1174 |
| UNT@2004-01-02 | UNT | -0.030% | -1.2% | 1929 |
| SRNE@2013-10-25 | SRNE | -0.030% | -1.1% | 777 |
| ASPS@2009-08-10 | ASPS | -0.030% | -1.1% | 2149 |
| RARE@2014-01-31 | RARE | -0.029% | -1.1% | 1706 |
| ZAGG@2009-11-10 | ZAGG | 0.028% | 1.1% | 1015 |
| RGNX@2015-09-17 | RGNX | 0.027% | 1.0% | 1012 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00100 | 295.4% | 0.2960% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00100 | 230.9% | -0.2310% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00102 | 171.6% | -0.1752% | -0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00110 | 134.8% | -0.1478% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00097 | 145.0% | 0.1403% | 0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00096 | 146.0% | 0.1400% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 130.4% | 0.1355% | 0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00116 | 103.9% | -0.1209% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00100 | 119.6% | 0.1193% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00091 | 130.0% | -0.1181% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.26 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **29,948**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
