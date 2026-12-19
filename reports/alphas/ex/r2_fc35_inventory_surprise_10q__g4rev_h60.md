# r2_fc35_inventory_surprise_10q__g4rev_h60

Control: +G4(revenue_q) alone (revenue growth, public at the release; rows of the G4 form); SIC 20-39 or 50-59 and inventory / assets > 5%; DECAY 60 from the 10-Q; other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.19 / -0.32 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.27 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -401% / 13% / 38% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.28 |
| IC t-stat (Newey-West, 10 lags) | 3.84 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0068 / 4.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.34 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / -0.64% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.08 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.11 | 0.04 |
| residual Sharpe after momentum and reversal | -0.19 | -0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.14 |
| rank IC x 100 | 0.35 | 0.34 |
| IC t-stat | 3.84 | 3.59 |
| P&L t-stat, gross, unsmoothed | 0.34 | 0.12 |
| Sharpe, gross, best-net half-life | 0.16 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.11 |
| best-net half-life | 20 | 10 |
| style R² | 0.62 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.18 | **-0.19** | 0.53 | 0.06 | 0.51 |
| unsmoothed (h0) | 0.11 | -0.32 | 0.53 | 0.07 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.10 | 0.18 | 0.02 | -0.01 | 0.06 | 0.63 | -0.09 | 0.44 | 0.08 | -0.39 | -0.35 | -0.24 | -0.27 | 0.51 | 0.62 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.11 | -1.03% | 1.14% | 9.0% |
| 2 | -0.17 | 0.14 | -0.56% | 0.78% | 6.2% |
| 5 | -0.07 | 0.18 | -0.23% | 0.59% | 4.7% |
| 10 | -0.03 | 0.18 | -0.11% | 0.47% | 3.7% |
| 20 | -0.03 | 0.16 | -0.09% | 0.38% | 3.0% |
| 40 | -0.03 | 0.14 | -0.10% | 0.33% | 2.6% |
| 60 | -0.03 | 0.13 | -0.12% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.35 | 0.36 | 0.37 | 0.37 | 0.38 | 0.38 | 0.38 | 0.36 | 0.35 | 0.37 | 0.36 | 0.36 | 0.34 | 0.34 | 0.34 | 0.36 | 0.36 | 0.36 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | -0.41 | -0.81 | -0.25 | -0.90 | -0.61 | -0.90 |
| 2013 | 0.11 | -0.05 | -0.52 | -0.52 | -1.28 | 0.10 | -0.25 |
| 2014 | 0.39 | 2.01 | 1.55 | 1.47 | 0.71 | 1.83 | 1.51 |
| 2015 | 0.93 | 1.35 | 1.09 | 1.32 | 0.90 | 1.44 | 1.24 |
| 2016 | -0.25 | -2.13 | -2.36 | -2.33 | -2.71 | -2.20 | -2.38 |
| 2017 | 1.00 | 2.66 | 2.33 | 2.99 | 2.42 | 2.44 | 2.21 |
| 2018 | -0.00 | -0.26 | -0.65 | -0.22 | -0.94 | -0.52 | -0.78 |
| 2019 | 0.28 | -0.46 | -0.76 | -0.63 | -1.11 | -0.42 | -0.64 |
| 2020 | 0.54 | -0.01 | -0.15 | -0.12 | -0.33 | 0.07 | -0.04 |
| 2021 | 0.31 | 0.45 | 0.23 | 0.46 | 0.07 | 0.45 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.18

- Top 1% of name-days: -401% of the gross P&L (13% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.90% against 0.61%).
- Against the market: long side 1.34% a year (Sharpe 0.58), short side -0.74% (Sharpe -0.28; positive = its names lagged the market); long share 223%. Raw: long 9.22%, short -8.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.05% | 0.04 | 0.36 |
| mid | 109% | 0.67% | 0.41 | 0.33 |
| high | -18% | -0.11% | -0.07 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.326% | -53.1% | 2285 |
| SOLR@2008-07-24 |  | 0.088% | 14.4% | 404 |
| LE@2014-04-07 | LE | 0.085% | 13.9% | 1689 |
| GPAC@2015-10-29 | PRPL | 0.084% | 13.7% | 442 |
| PTC@2004-01-02 | PAR | 0.077% | 12.5% | 442 |
| THO@2004-01-02 | THO | 0.076% | 12.4% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.074% | 12.0% | 2478 |
| GNRC@2010-02-11 | GNRC | 0.073% | 11.9% | 2469 |
| AKN@2004-11-24 | AKRX | 0.072% | 11.7% | 1709 |
| STX@2004-01-02 | STX | -0.072% | -11.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00937 | 103.9% | -0.9741% | -15.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00541 | 134.8% | -0.7300% | -11.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00802 | 68.6% | -0.5500% | -9.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00532 | 92.7% | -0.4935% | -8.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00525 | -92.8% | 0.4872% | 8.0% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00368 | 114.4% | 0.4208% | 6.9% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00578 | 67.9% | -0.3920% | -6.4% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00644 | -60.0% | 0.3861% | 6.3% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00365 | 92.8% | -0.3390% | -5.5% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00520 | 57.4% | -0.2983% | -4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: -570% of the gross P&L (12% of the absolute contributions); top 10 names: -82%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.62% against 0.36%).
- Against the market: long side 1.08% a year (Sharpe 0.47), short side -0.73% (Sharpe -0.28; positive = its names lagged the market); long share 308%. Raw: long 8.95%, short -8.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.19% | 0.13 | 0.36 |
| mid | 110% | 0.39% | 0.24 | 0.33 |
| high | -63% | -0.22% | -0.15 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.241% | -67.4% | 2087 |
| UNFI@2004-01-02 | UNFI | -0.090% | -25.3% | 2300 |
| SOLR@2008-07-24 |  | 0.087% | 24.3% | 270 |
| GPAC@2015-10-29 | PRPL | 0.084% | 23.6% | 407 |
| LE@2014-04-07 | LE | 0.083% | 23.3% | 1521 |
| CMTL@2004-01-02 | CMTL | -0.078% | -22.0% | 2274 |
| PTC@2004-01-02 | PAR | 0.078% | 21.8% | 306 |
| GBX@2004-01-02 | GBX | -0.073% | -20.3% | 1742 |
| OMI@2004-01-02 | OMI | -0.073% | -20.3% | 2123 |
| GPRO@2014-06-26 | GPRO | -0.070% | -19.7% | 1131 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00571 | 134.8% | -0.7700% | -21.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00617 | 103.9% | -0.6409% | -18.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00787 | 68.6% | -0.5399% | -15.1% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00856 | -60.0% | 0.5135% | 14.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00547 | 92.7% | -0.5073% | -14.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00527 | -92.8% | 0.4888% | 13.7% | yes |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00718 | 67.9% | -0.4875% | -13.7% |  |
| 2021-02-04 | GME@2004-01-02 | GME | -0.00919 | -42.1% | 0.3870% | 10.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00335 | 114.4% | 0.3835% | 10.8% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00357 | 92.8% | -0.3315% | -9.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.41 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **86,389**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
