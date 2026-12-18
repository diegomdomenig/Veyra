# r2_fs29_cover_vs_bs_gap__dev

-(X - median of the firm's X in its previous 8 filings, at least 4): the change against the firm's own normal pace (strips the firm type), held 42 sessions.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.16 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.32 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -286% / 13% / 55% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.90 |
| IC t-stat (Newey-West, 10 lags) | 2.79 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.62 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / -0.58% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.41 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.18 | 0.37 |
| residual Sharpe after momentum and reversal | 0.16 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.55 |
| rank IC x 100 | 0.13 | 0.16 |
| IC t-stat | 2.79 | 3.10 |
| P&L t-stat, gross, unsmoothed | 0.62 | 1.24 |
| Sharpe, gross, best-net half-life | 0.14 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.04 |
| best-net half-life | 40 | 40 |
| style R² | 0.05 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.19 | **0.16** | -0.02 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.18 | 0.13 | -0.00 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.02 | -0.08 | 0.07 | -0.01 | -0.01 | -0.11 | -0.06 | 0.05 | -0.01 | -0.01 | 0.04 | 0.08 | 0.04 | 0.08 | 0.05 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | 0.18 | -1.79% | 1.96% | 15.5% |
| 2 | -0.61 | 0.12 | -1.25% | 1.24% | 9.9% |
| 5 | -0.45 | 0.19 | -0.77% | 0.84% | 6.7% |
| 10 | -0.34 | 0.19 | -0.54% | 0.60% | 4.8% |
| 20 | -0.28 | 0.17 | -0.46% | 0.48% | 3.8% |
| 40 | -0.25 | 0.14 | -0.42% | 0.41% | 3.2% |
| 60 | -0.29 | 0.08 | -0.50% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.12 | 0.11 | 0.12 | 0.10 | 0.13 | 0.13 | 0.14 | 0.13 | 0.12 | 0.11 | 0.10 | 0.09 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.10 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | -1.26 | -1.80 | -0.52 | -1.52 | -0.57 | -0.98 |
| 2013 | 0.00 | 0.78 | 0.20 | 0.22 | -0.99 | 0.58 | 0.16 |
| 2014 | 0.33 | 0.72 | 0.12 | 0.45 | -0.76 | -0.13 | -0.55 |
| 2015 | 0.01 | -0.48 | -1.04 | 0.54 | -0.46 | -0.33 | -0.74 |
| 2016 | -0.01 | -0.18 | -0.70 | -0.67 | -1.63 | 0.00 | -0.43 |
| 2017 | 0.10 | 1.33 | 0.65 | -0.12 | -1.46 | 0.71 | 0.23 |
| 2018 | 0.41 | 0.70 | 0.06 | 0.75 | -0.33 | 1.97 | 1.49 |
| 2019 | 0.10 | -0.62 | -1.18 | 0.79 | -0.46 | -0.72 | -1.08 |
| 2020 | 0.06 | 0.27 | -0.15 | -0.10 | -0.95 | 0.25 | -0.09 |
| 2021 | 0.35 | 0.89 | 0.46 | 0.56 | -0.07 | 0.15 | -0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.19

- Top 1% of name-days: -286% of the gross P&L (13% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.48% against 0.31%).
- Against the market: long side 1.04% a year (Sharpe 0.68), short side -0.74% (Sharpe -0.46; positive = its names lagged the market); long share 345%. Raw: long 8.90%, short -8.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.05% | -0.05 | 0.33 |
| mid | -2% | -0.01% | -0.01 | 0.35 |
| high | 118% | 0.37% | 0.42 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LTD@2004-01-02 |  | 0.091% | 29.3% | 2433 |
| HPQ@2004-01-02 | HPQ | 0.084% | 26.9% | 2517 |
| JBL@2004-01-02 | JBL | 0.070% | 22.6% | 2511 |
| PMTC@2004-01-02 | PTC | -0.068% | -21.7% | 2517 |
| KPTI@2013-11-06 | KPTI | -0.059% | -18.8% | 1623 |
| RH@2012-11-02 | RH | 0.056% | 17.9% | 1953 |
| GME@2004-01-02 | GME | -0.053% | -17.0% | 2285 |
| CLVS@2011-11-16 | CLVS | 0.052% | 16.6% | 1913 |
| MFRM@2011-11-18 |  | -0.051% | -16.4% | 884 |
| ISIS@2004-01-02 | IONS | 0.050% | 16.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00452 | 114.4% | -0.5164% | -16.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00164 | 168.1% | 0.2760% | 8.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00254 | 108.0% | -0.2748% | -8.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00149 | 171.6% | 0.2558% | 8.2% |  |
| 2012-01-26 | PMTC@2004-01-02 | PMTC | -0.01345 | 18.9% | -0.2537% | -8.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00240 | 101.1% | -0.2422% | -7.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00214 | 112.2% | -0.2402% | -7.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00173 | 134.8% | -0.2329% | -7.5% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00311 | 72.5% | -0.2257% | -7.3% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00272 | 82.2% | 0.2235% | 7.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: -130% of the gross P&L (16% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.72% against 0.41%).
- Against the market: long side 1.33% a year (Sharpe 0.67), short side -0.92% (Sharpe -0.40; positive = its names lagged the market); long share 328%. Raw: long 9.20%, short -8.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 158% | 0.65% | 0.52 | 0.32 |
| mid | -94% | -0.39% | -0.27 | 0.35 |
| high | 36% | 0.15% | 0.11 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.201% | -48.7% | 1491 |
| PMTC@2004-01-02 | PTC | -0.171% | -41.5% | 1682 |
| CVM@2004-01-02 | CVM | -0.138% | -33.5% | 205 |
| JBL@2004-01-02 | JBL | 0.138% | 33.5% | 1596 |
| GPS@2004-01-02 | GPS | -0.134% | -32.6% | 1689 |
| LTD@2004-01-02 |  | 0.116% | 28.1% | 1620 |
| LE@2014-04-07 | LE | 0.116% | 28.0% | 1019 |
| BBY@2004-01-02 | BBY | 0.107% | 26.0% | 1603 |
| MU@2004-01-02 | MU | -0.107% | -25.8% | 1676 |
| ARUN@2007-03-27 | ARUN | 0.101% | 24.5% | 570 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00863 | 134.8% | -1.1635% | -28.3% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01418 | 72.5% | -1.0283% | -25.0% |  |
| 2012-01-26 | PMTC@2004-01-02 | PMTC | -0.04913 | 18.9% | -0.9270% | -22.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00705 | 92.7% | -0.6539% | -15.9% |  |
| 2013-01-31 | LQDT@2006-02-23 | LQDT | -0.02716 | -22.4% | 0.6083% | 14.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00810 | 67.9% | -0.5498% | -13.4% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.01115 | 45.4% | -0.5062% | -12.3% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00839 | -60.0% | 0.5035% | 12.2% |  |
| 2012-02-02 | GPS@2004-01-02 | GPS | -0.04612 | 10.6% | -0.4909% | -11.9% |  |
| 2012-07-26 | QSII@2004-01-02 | QSII | -0.01510 | -32.5% | 0.4907% | 11.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.11 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **11,048**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
