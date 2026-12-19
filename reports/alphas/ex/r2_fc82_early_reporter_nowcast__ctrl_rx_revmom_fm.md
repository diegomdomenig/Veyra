# r2_fc82_early_reporter_nowcast__ctrl_rx_revmom_fm

Control: rx_fund_revmom_fm (fundamental and macro kNN peers: peer-spread reversal plus 12-1 month peer momentum) delayed one session.

Family FU-C, catalogue idea FC82; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.14** |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.83 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.15 / 1.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 3.90 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 3.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.11 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 10.3% |
| cost-model cost a year | 3.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.44% / 0.74% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.53 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 1.08 | 0.53 |
| residual Sharpe after momentum and reversal | 0.83 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 0.54 |
| rank IC x 100 | 0.41 | 0.49 |
| IC t-stat | 3.90 | 3.52 |
| P&L t-stat, gross, unsmoothed | 3.11 | 1.76 |
| Sharpe, gross, best-net half-life | 0.84 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | -0.16 |
| best-net half-life | 10 | 10 |
| style R² | 0.57 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.14 | **0.83** | 0.37 | 0.43 | 0.71 |
| unsmoothed (h0) | 1.08 | 0.65 | 0.27 | 0.44 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | -0.02 | 0.21 | 0.01 | -0.03 | 0.16 | 0.62 | -0.31 | 0.39 | -0.02 | -0.29 | -0.31 | -0.25 | -0.26 | 0.36 | 0.57 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.49 | 1.08 | -6.56% | 9.13% | 72.5% |
| 2 | -0.40 | 1.14 | -1.10% | 3.96% | 31.4% |
| 5 | 0.09 | 0.98 | 0.24% | 2.12% | 16.8% |
| 10 | 0.24 | 0.84 | 0.62% | 1.30% | 10.3% |
| 20 | 0.23 | 0.65 | 0.58% | 0.84% | 6.7% |
| 40 | 0.20 | 0.53 | 0.51% | 0.59% | 4.7% |
| 60 | 0.19 | 0.48 | 0.49% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.46 | 0.40 | 0.21 | 0.33 | 0.40 | 0.40 | 0.27 | 0.23 | 0.35 | 0.41 | 0.44 | 0.34 | 0.28 | 0.37 | 0.40 | 0.36 | 0.29 | 0.31 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.76 | 2.03 | -1.34 | 3.20 | -3.94 | 1.28 | -0.01 |
| 2013 | 0.28 | 2.38 | -1.01 | 2.10 | -5.57 | 1.25 | -0.02 |
| 2014 | -0.24 | -0.02 | -2.44 | -0.74 | -6.51 | -0.21 | -1.19 |
| 2015 | 0.93 | 2.09 | 0.37 | 1.68 | -2.79 | 1.51 | 0.94 |
| 2016 | -0.30 | -0.44 | -2.72 | -0.28 | -5.58 | -0.33 | -1.14 |
| 2017 | 0.58 | 1.29 | -1.43 | 1.96 | -4.88 | 0.55 | -0.41 |
| 2018 | 0.90 | 2.46 | 0.47 | 2.64 | -2.47 | 1.82 | 1.16 |
| 2019 | -0.10 | -0.25 | -2.02 | -0.58 | -5.06 | 0.09 | -0.52 |
| 2020 | 1.29 | 2.19 | 1.39 | 2.47 | 0.76 | 1.72 | 1.38 |
| 2021 | 0.04 | 0.68 | -0.42 | -0.21 | -2.91 | 0.55 | 0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.14

- Top 1% of name-days: 44% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 3.04% against 3.11%).
- Against the market: long side 1.88% a year (Sharpe 1.10), short side 1.23% (Sharpe 0.95; positive = its names lagged the market); long share 60%. Raw: long 9.76%, short -6.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.57% | 0.54 | 0.33 |
| mid | 45% | 1.40% | 1.10 | 0.34 |
| high | 37% | 1.15% | 0.94 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.055% | -1.8% | 2245 |
| MGNX@2013-10-10 | MGNX | 0.050% | 1.6% | 1723 |
| KRA@2009-12-17 | KRA | -0.032% | -1.0% | 2458 |
| SGMS@2004-01-02 | SGMS | -0.031% | -1.0% | 2517 |
| FLGT@2016-09-29 | FLGT | 0.030% | 1.0% | 421 |
| TGI@2004-01-02 | TGI | 0.030% | 1.0% | 2517 |
| NAV@2004-01-02 |  | 0.030% | 1.0% | 2396 |
| MSTR@2004-01-02 | MSTR | -0.029% | -0.9% | 2479 |
| WFR@2004-01-02 | SUNE | 0.028% | 0.9% | 633 |
| PBYI@2012-10-19 | PBYI | 0.028% | 0.9% | 1933 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00127 | 295.4% | 0.3764% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00129 | 230.9% | 0.2972% | 1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00167 | 130.4% | 0.2178% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00125 | 170.8% | 0.2134% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00098 | 171.6% | 0.1677% | 0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00109 | 146.0% | 0.1591% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00118 | 134.8% | -0.1591% | -0.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00176 | 88.3% | 0.1557% | 0.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00151 | 95.9% | 0.1444% | 0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00123 | 103.9% | -0.1281% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.08

- Top 1% of name-days: 39% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 2.76% against 2.83%).
- Against the market: long side 1.83% a year (Sharpe 1.15), short side 1.00% (Sharpe 0.76; positive = its names lagged the market); long share 65%. Raw: long 9.71%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.84% | 0.81 | 0.34 |
| mid | 39% | 1.10% | 0.89 | 0.34 |
| high | 31% | 0.89% | 0.79 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.087% | -3.1% | 2245 |
| MGNX@2013-10-10 | MGNX | 0.050% | 1.8% | 1723 |
| PBYI@2012-10-19 | PBYI | 0.049% | 1.7% | 1933 |
| LCI@2004-01-02 | LCI | 0.040% | 1.4% | 1618 |
| AVII@2004-01-02 | SRPT | -0.035% | -1.3% | 2309 |
| CHRS@2014-11-06 | CHRS | 0.033% | 1.2% | 1471 |
| SLCA@2012-02-01 | SLCA | 0.032% | 1.1% | 1681 |
| WYNw@2006-07-19 | TNL | 0.031% | 1.1% | 2515 |
| SGMS@2004-01-02 | SGMS | -0.030% | -1.1% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.030% | 1.0% | 2312 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00134 | 295.4% | 0.3968% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00110 | 230.9% | 0.2544% | 0.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00205 | 103.9% | -0.2131% | -0.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00216 | 88.3% | 0.1909% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00110 | 170.8% | 0.1880% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 130.4% | 0.1566% | 0.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00087 | 172.2% | -0.1499% | -0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00102 | 146.0% | 0.1489% | 0.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00155 | 95.9% | 0.1488% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00083 | 171.6% | 0.1426% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.30 | 0.74 |

## Trials

Trials in this window, every evaluation counted: **90,617**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
