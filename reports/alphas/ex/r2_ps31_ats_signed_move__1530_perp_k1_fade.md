# r2_ps31_ats_signed_move__1530_perp_k1_fade

__1530_perp_k1, small-trade side only: z min(g, 0).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.78 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.19 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 15% / 0% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 1.77 |
| IC t-stat (Newey-West, 10 lags) | 4.39 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | 0.0078 / 4.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.98 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.04 |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -2.40 |
| annual return, net of 5 bps | -1.39% |
| daily turnover | 27.0% |
| cost-model cost a year | 9.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.67% / 0.59% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 0.72 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.05 | 0.59 |
| residual Sharpe after momentum and reversal | 0.78 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.76 |
| rank IC x 100 | 0.49 | 0.54 |
| IC t-stat | 4.39 | 3.97 |
| P&L t-stat, gross, unsmoothed | 2.98 | 1.94 |
| Sharpe, gross, best-net half-life | 0.72 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.26 |
| best-net half-life | 20 | 40 |
| style R² | 0.66 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.11 | **0.78** | 0.02 | 0.63 | 0.55 |
| unsmoothed (h0) | 1.05 | 0.82 | 0.03 | 0.23 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.35 | 0.15 | -0.10 | 0.05 | 0.30 | -0.27 | -0.70 | -0.04 | -0.27 | 0.11 | 0.24 | 0.10 | 0.14 | 0.02 | 0.66 | -1.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.63 | 1.05 | -14.51% | 16.96% | 134.6% |
| 2 | -2.04 | 1.11 | -6.47% | 9.75% | 77.4% |
| 5 | -1.04 | 1.04 | -3.37% | 6.51% | 51.6% |
| 10 | -0.60 | 0.94 | -1.92% | 4.69% | 37.2% |
| 20 | -0.44 | 0.72 | -1.39% | 3.40% | 27.0% |
| 40 | -0.46 | 0.41 | -1.46% | 2.52% | 20.0% |
| 60 | -0.50 | 0.25 | -1.60% | 2.15% | 17.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.00 | -0.09 | 0.04 | -0.17 | -0.02 | 0.02 | -0.05 | -0.08 | -0.17 | -0.08 | 0.05 | 0.07 | 0.09 | -0.10 | -0.10 | -0.02 | 0.10 | 0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.90 | -4.75 | 0.17 | -11.50 | 1.27 | -0.63 |
| 2013 | 0.50 | 1.56 | -5.21 | 0.69 | -11.43 | 0.21 | -1.80 |
| 2014 | 0.58 | 0.01 | -4.19 | 0.68 | -7.99 | -0.86 | -2.04 |
| 2015 | 0.67 | 0.77 | -3.48 | 1.02 | -7.21 | -0.44 | -1.62 |
| 2016 | 0.72 | 1.82 | -2.41 | 2.49 | -4.88 | 1.89 | 0.38 |
| 2017 | 0.68 | 1.80 | -4.48 | 2.24 | -8.59 | 0.56 | -1.52 |
| 2018 | 0.61 | 3.82 | -1.73 | 3.58 | -6.24 | 1.02 | -0.95 |
| 2019 | 0.12 | -0.57 | -5.35 | -0.01 | -9.17 | 0.57 | -1.30 |
| 2020 | 0.44 | 1.71 | 0.30 | 0.19 | -3.04 | 1.85 | 1.28 |
| 2021 | 0.54 | 0.75 | -1.59 | 1.67 | -3.51 | 0.78 | -0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.11

- Top 1% of name-days: 55% of the gross P&L (15% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 3.51% against 3.53%).
- Against the market: long side 2.13% a year (Sharpe 0.85), short side 1.41% (Sharpe 1.06; positive = its names lagged the market); long share 60%. Raw: long 10.00%, short -6.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.67% | 1.35 | 0.33 |
| mid | 33% | 1.17% | 0.86 | 0.34 |
| high | 20% | 0.70% | 0.51 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MBI@2004-01-02 | MBI | -0.037% | -1.0% | 2517 |
| GES@2004-01-02 | GES | 0.035% | 1.0% | 2517 |
| ZAGG@2009-11-10 | ZAGG | 0.035% | 1.0% | 1017 |
| UNT@2004-01-02 | UNT | -0.032% | -0.9% | 1929 |
| SPPI@2004-01-02 | SPPI | 0.032% | 0.9% | 1557 |
| TRGP@2010-12-07 | TRGP | -0.032% | -0.9% | 2502 |
| LGIH@2013-11-07 | LGIH | 0.031% | 0.9% | 1539 |
| SEAS@2013-04-19 | SEAS | -0.031% | -0.9% | 1897 |
| NCLH@2013-01-18 | NCLH | -0.030% | -0.9% | 1979 |
| LCI@2004-01-02 | LCI | 0.030% | 0.8% | 1569 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00197 | 146.0% | 0.2876% | 0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00174 | 134.8% | -0.2348% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00179 | 130.4% | 0.2337% | 0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00194 | 99.8% | 0.1935% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00133 | 145.0% | 0.1930% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00080 | 230.9% | -0.1846% | -0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00139 | 124.5% | 0.1730% | 0.5% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | 0.00284 | -55.6% | -0.1579% | -0.4% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00266 | -58.4% | -0.1552% | -0.4% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.00270 | 52.4% | -0.1416% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.05

- Top 1% of name-days: 12% of the gross P&L (14% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 2.73% against 2.70%).
- Against the market: long side 1.43% a year (Sharpe 0.64), short side 1.27% (Sharpe 0.82; positive = its names lagged the market); long share 53%. Raw: long 9.32%, short -6.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 1.85% | 1.65 | 0.33 |
| mid | 30% | 0.80% | 0.66 | 0.34 |
| high | 2% | 0.05% | 0.05 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | -0.048% | -1.8% | 2150 |
| MBI@2004-01-02 | MBI | -0.043% | -1.6% | 2517 |
| ZAGG@2009-11-10 | ZAGG | 0.036% | 1.3% | 1017 |
| GES@2004-01-02 | GES | 0.036% | 1.3% | 2517 |
| BAS@2005-12-09 | BAS | -0.035% | -1.3% | 1348 |
| CHUY@2012-07-24 | CHUY | 0.034% | 1.3% | 2048 |
| OVAS@2013-04-30 | OVAS | -0.033% | -1.2% | 428 |
| CEMP@2012-02-03 | CEMP | 0.032% | 1.2% | 448 |
| PENN@2004-01-02 | PENN | -0.031% | -1.1% | 2517 |
| UNT@2004-01-02 | UNT | -0.031% | -1.1% | 1929 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00122 | 230.9% | -0.2806% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00130 | 171.6% | -0.2228% | -0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00120 | 146.0% | 0.1757% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00123 | 134.8% | -0.1655% | -0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00143 | 108.0% | 0.1545% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00117 | 130.4% | 0.1525% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00116 | 124.5% | 0.1444% | 0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00138 | 99.8% | 0.1376% | 0.5% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00192 | 65.2% | -0.1252% | -0.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00130 | 95.9% | -0.1245% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.39 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **30,830**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
