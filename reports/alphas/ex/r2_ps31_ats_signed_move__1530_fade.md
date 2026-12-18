# r2_ps31_ats_signed_move__1530_fade

__1530_reg, small-trade side only: sum 2^-j z min(g, 0).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.10** |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.82 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.13 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 2.65 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 24% |
| event IC (scored names only), mean / t-stat | 0.0035 / 2.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.31 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.17 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -1.50 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 18.2% |
| cost-model cost a year | 6.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.43% / 0.53% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.79 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.08 | 0.61 |
| residual Sharpe after momentum and reversal | 0.82 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 1.13 | 0.80 |
| rank IC x 100 | 0.28 | 0.32 |
| IC t-stat | 2.65 | 2.49 |
| P&L t-stat, gross, unsmoothed | 3.31 | 2.12 |
| Sharpe, gross, best-net half-life | 0.67 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.08 |
| best-net half-life | 20 | 20 |
| style R² | 0.62 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.10 | **0.82** | -0.01 | 0.62 | 0.69 |
| unsmoothed (h0) | 1.08 | 0.76 | 0.01 | 0.37 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.36 | 0.15 | -0.13 | 0.06 | 0.30 | -0.34 | -0.61 | -0.10 | -0.29 | 0.15 | 0.27 | 0.13 | 0.16 | -0.02 | 0.62 | -1.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.09 | 1.08 | -7.52% | 9.89% | 78.5% |
| 2 | -1.17 | 1.10 | -3.29% | 6.14% | 48.7% |
| 5 | -0.56 | 1.02 | -1.62% | 4.30% | 34.1% |
| 10 | -0.26 | 0.92 | -0.75% | 3.16% | 25.1% |
| 20 | -0.20 | 0.67 | -0.58% | 2.29% | 18.2% |
| 40 | -0.27 | 0.38 | -0.81% | 1.68% | 13.3% |
| 60 | -0.34 | 0.22 | -1.02% | 1.43% | 11.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.01 | -0.11 | -0.04 | -0.14 | -0.03 | -0.05 | -0.08 | -0.13 | -0.15 | 0.04 | 0.09 | 0.05 | -0.03 | -0.13 | -0.09 | 0.01 | 0.04 | 0.03 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 2.18 | -2.47 | 1.83 | -6.24 | 1.24 | -0.17 |
| 2013 | 0.20 | 1.95 | -3.22 | 1.52 | -7.08 | -0.30 | -1.92 |
| 2014 | 0.03 | -0.31 | -3.31 | -0.46 | -5.97 | -0.62 | -1.56 |
| 2015 | 0.39 | 0.91 | -2.26 | 1.24 | -4.38 | -0.72 | -1.61 |
| 2016 | 0.44 | 1.54 | -1.71 | 2.27 | -3.09 | 2.13 | 0.93 |
| 2017 | 0.67 | 2.29 | -2.26 | 2.98 | -4.97 | 1.04 | -0.53 |
| 2018 | 0.35 | 2.14 | -2.07 | 2.69 | -3.96 | 0.25 | -1.24 |
| 2019 | -0.20 | -0.98 | -4.53 | -0.81 | -7.06 | 1.12 | -0.28 |
| 2020 | 0.52 | 2.09 | 1.11 | 1.25 | -0.59 | 1.51 | 1.09 |
| 2021 | 0.38 | 0.83 | -1.01 | 1.04 | -2.54 | 1.02 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.10

- Top 1% of name-days: 81% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 2.97% against 3.10%).
- Against the market: long side 1.98% a year (Sharpe 0.91), short side 1.13% (Sharpe 1.04; positive = its names lagged the market); long share 64%. Raw: long 9.85%, short -6.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 1.39% | 1.19 | 0.34 |
| mid | 28% | 0.86% | 0.69 | 0.34 |
| high | 27% | 0.85% | 0.77 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.042% | 1.4% | 1936 |
| GCO@2004-01-02 | GCO | 0.035% | 1.1% | 2517 |
| ADNT@2016-10-31 | ADNT | -0.032% | -1.0% | 1012 |
| AXL@2004-01-02 | AXL | 0.032% | 1.0% | 2075 |
| SGMS@2004-01-02 | SGMS | -0.030% | -1.0% | 2517 |
| UNT@2004-01-02 | UNT | -0.030% | -1.0% | 1929 |
| INSP@2004-01-02 | BCOR | -0.028% | -0.9% | 2517 |
| RETA@2016-05-26 | RETA | 0.028% | 0.9% | 802 |
| LCI@2004-01-02 | LCI | 0.028% | 0.9% | 1567 |
| SRNE@2013-10-25 | SRNE | -0.027% | -0.9% | 777 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00132 | 295.4% | 0.3885% | 1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00160 | 146.0% | 0.2338% | 0.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00199 | 109.7% | 0.2179% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00160 | 130.4% | 0.2089% | 0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00160 | 124.5% | 0.1986% | 0.6% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00185 | 70.5% | 0.1303% | 0.4% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00151 | -85.4% | 0.1288% | 0.4% | yes |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00148 | 85.2% | 0.1263% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00100 | 119.6% | 0.1191% | 0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00091 | 130.0% | -0.1180% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.08

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 2.55% against 2.63%).
- Against the market: long side 1.61% a year (Sharpe 0.78), short side 1.02% (Sharpe 0.84; positive = its names lagged the market); long share 61%. Raw: long 9.50%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 1.78% | 1.67 | 0.34 |
| mid | 23% | 0.60% | 0.52 | 0.34 |
| high | 9% | 0.25% | 0.26 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | -0.036% | -1.4% | 1929 |
| INT@2004-01-02 | INT | 0.031% | 1.2% | 2517 |
| GGC@2004-01-02 |  | -0.030% | -1.2% | 1174 |
| ZAGG@2009-11-10 | ZAGG | 0.029% | 1.1% | 1015 |
| LCI@2004-01-02 | LCI | 0.029% | 1.1% | 1567 |
| VC@2011-01-10 | VC | -0.029% | -1.1% | 2480 |
| GTT@2013-06-17 | GTT | 0.029% | 1.1% | 783 |
| PBYI@2012-10-19 | PBYI | 0.029% | 1.1% | 1936 |
| KMRT@2004-01-02 | SHLD | -0.026% | -1.0% | 1490 |
| AEL@2004-01-02 | AEL | -0.025% | -0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00102 | 295.4% | 0.3005% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00121 | 230.9% | -0.2785% | -1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00107 | 146.0% | 0.1562% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00116 | 124.5% | 0.1443% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00106 | 130.4% | 0.1387% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00102 | 130.0% | -0.1325% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00090 | 145.0% | 0.1308% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00097 | 119.6% | 0.1156% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00102 | 109.7% | 0.1116% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00103 | 108.0% | 0.1115% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.12 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **28,926**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
