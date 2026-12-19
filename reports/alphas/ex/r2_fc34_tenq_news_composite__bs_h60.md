# r2_fc34_tenq_news_composite__bs_h60

__bs (no cash flow) at DECAY 60; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.59 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.45 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 126% / 13% / -8% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.34 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / -0.14% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.70 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.43 | 0.52 |
| residual Sharpe after momentum and reversal | 0.59 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.60 |
| rank IC x 100 | 0.02 | 0.01 |
| IC t-stat | 0.34 | 0.20 |
| P&L t-stat, gross, unsmoothed | 1.33 | 1.61 |
| Sharpe, gross, best-net half-life | 0.56 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.59** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.43 | 0.56 | -0.04 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | -0.03 | -0.05 | 0.03 | 0.08 | -0.06 | 0.02 | -0.27 | 0.05 | 0.04 | 0.02 | 0.06 | 0.09 | 0.02 | 0.10 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 0.43 | -0.68% | 1.05% | 8.4% |
| 2 | -0.28 | 0.39 | -0.41% | 0.72% | 5.7% |
| 5 | -0.14 | 0.42 | -0.20% | 0.56% | 4.4% |
| 10 | -0.03 | 0.46 | -0.04% | 0.45% | 3.6% |
| 20 | 0.09 | 0.52 | 0.13% | 0.37% | 3.0% |
| 40 | 0.17 | 0.56 | 0.25% | 0.33% | 2.6% |
| 60 | 0.19 | 0.56 | 0.29% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.00 | -0.02 | -0.03 | -0.03 | -0.03 | -0.02 | -0.01 | -0.00 | -0.01 | -0.00 | -0.00 | 0.01 | 0.02 | 0.02 | 0.03 | -0.00 | -0.01 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.94 | 0.68 | 0.33 | -0.39 | 0.94 | 0.68 |
| 2013 | -0.02 | 1.79 | 1.33 | 0.29 | -0.84 | 1.79 | 1.33 |
| 2014 | 0.04 | 1.50 | 1.02 | 1.58 | 0.34 | 1.50 | 1.02 |
| 2015 | 0.09 | -0.10 | -0.52 | 1.10 | -0.01 | -0.10 | -0.52 |
| 2016 | 0.09 | 1.04 | 0.60 | 0.99 | -0.07 | 1.04 | 0.60 |
| 2017 | 0.18 | 0.13 | -0.30 | 1.21 | 0.12 | 0.13 | -0.30 |
| 2018 | -0.01 | 0.37 | -0.04 | -0.12 | -1.10 | 0.37 | -0.04 |
| 2019 | -0.17 | -0.48 | -0.90 | 0.02 | -1.06 | -0.48 | -0.90 |
| 2020 | -0.13 | -0.66 | -1.00 | -0.63 | -1.32 | -0.66 | -1.00 |
| 2021 | 0.11 | 1.62 | 1.29 | 0.66 | -0.09 | 1.62 | 1.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: 126% of the gross P&L (13% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.66% against 0.84%).
- Against the market: long side 0.96% a year (Sharpe 0.65), short side -0.14% (Sharpe -0.09; positive = its names lagged the market); long share 117%. Raw: long 8.84%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.05% | 0.05 | 0.28 |
| mid | 8% | 0.07% | 0.07 | 0.30 |
| high | 86% | 0.72% | 0.78 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APOL@2004-01-02 |  | 0.083% | 9.9% | 1294 |
| BIIB@2004-01-02 | BIIB | 0.073% | 8.7% | 2517 |
| PTC@2004-01-02 | PAR | -0.063% | -7.5% | 442 |
| HD@2004-01-02 | HD | -0.060% | -7.1% | 2517 |
| AMZN@2004-01-02 | AMZN | -0.057% | -6.8% | 2517 |
| GME@2004-01-02 | GME | 0.055% | 6.6% | 2249 |
| GKOS@2015-06-25 | GKOS | -0.051% | -6.0% | 1042 |
| SPWRA@2008-09-30 | SPWR | 0.049% | 5.8% | 2189 |
| CMVT@2004-01-02 | CMVT | -0.048% | -5.7% | 42 |
| VIA.B@2004-01-02 | VIAC | -0.047% | -5.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.01192 | -48.4% | -0.5776% | -6.9% |  |
| 2012-10-31 | WRNC@2004-01-02 | WRC | 0.00809 | 38.7% | 0.3134% | 3.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00133 | 230.9% | 0.3083% | 3.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00195 | 130.4% | 0.2537% | 3.0% |  |
| 2012-07-26 | TEX@2004-01-02 | TEX | 0.00816 | 29.2% | 0.2384% | 2.8% |  |
| 2012-02-28 | APOL@2004-01-02 | APOL | -0.01387 | -16.3% | 0.2256% | 2.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00135 | 151.2% | 0.2040% | 2.4% |  |
| 2012-05-10 | CSCO@2004-01-02 | CSCO | 0.01904 | -10.5% | -0.1997% | -2.4% |  |
| 2012-10-04 | INFA@2004-01-02 | INFA | -0.00824 | -22.6% | 0.1862% | 2.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00137 | 134.8% | 0.1852% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: 101% of the gross P&L (12% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.46% against 0.62%).
- Against the market: long side 0.86% a year (Sharpe 0.61), short side -0.25% (Sharpe -0.17; positive = its names lagged the market); long share 140%. Raw: long 8.73%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.20% | 0.22 | 0.29 |
| mid | -25% | -0.15% | -0.16 | 0.31 |
| high | 92% | 0.57% | 0.60 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | 0.099% | 16.0% | 2247 |
| APOL@2004-01-02 |  | 0.066% | 10.7% | 1175 |
| FST@2004-01-02 | FST | -0.057% | -9.2% | 287 |
| WDC@2004-01-02 | WDC | 0.050% | 8.1% | 2310 |
| NIHD@2004-01-02 | NIHD | 0.047% | 7.6% | 380 |
| JOYG@2004-01-02 |  | 0.045% | 7.3% | 1195 |
| GME@2004-01-02 | GME | 0.044% | 7.0% | 1773 |
| STJ@2004-01-02 |  | -0.043% | -6.9% | 1163 |
| W@2014-10-02 | W | -0.043% | -6.9% | 1115 |
| ADBE@2004-01-02 | ADBE | 0.042% | 6.8% | 2263 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | INFA@2004-01-02 | INFA | -0.00868 | -27.6% | 0.2398% | 3.9% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00486 | -48.4% | -0.2356% | -3.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00239 | 95.9% | -0.2289% | -3.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00169 | 130.4% | 0.2199% | 3.6% |  |
| 2012-04-02 | AVP@2004-01-02 | AVP | 0.01260 | 17.3% | 0.2173% | 3.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00155 | 134.8% | 0.2088% | 3.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00136 | 151.2% | 0.2054% | 3.3% |  |
| 2012-11-05 | BMRN@2004-01-02 | BMRN | 0.00657 | 31.2% | 0.2049% | 3.3% |  |
| 2012-08-30 | FSLR@2006-11-17 | FSLR | 0.01089 | -18.7% | -0.2038% | -3.3% |  |
| 2016-02-16 | ADT@2012-10-01 | ADT | 0.00422 | 47.5% | 0.2004% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.01 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **83,729**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
