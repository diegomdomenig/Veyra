# r2_in25_sell_abnormal_breadth__ctrl_dxclu_ev

IN25 control: the old dx_insider_sell_cluster_ev (the same count with the 126-session return removed on the names with sales only), 21 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.50 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.59 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -5% / 14% / -77% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.26 |
| IC t-stat (Newey-West, 10 lags) | 4.11 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0053 / 2.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.44 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / 0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.57.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.41 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.49 | 0.35 |
| residual Sharpe after momentum and reversal | 0.50 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.30 |
| rank IC x 100 | 0.54 | 0.14 |
| IC t-stat | 4.11 | 1.32 |
| P&L t-stat, gross, unsmoothed | 1.44 | 1.01 |
| Sharpe, gross, best-net half-life | 0.60 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.05 |
| best-net half-life | 40 | 40 |
| style R² | 0.09 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.60 | **0.50** | 0.01 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.49 | 0.54 | -0.00 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.01 | 0.09 | -0.07 | 0.10 | 0.05 | -0.02 | -0.15 | -0.08 | 0.01 | 0.01 | 0.06 | -0.06 | 0.05 | 0.07 | 0.09 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.28 | 0.49 | -1.78% | 2.20% | 17.5% |
| 2 | -0.83 | 0.40 | -1.11% | 1.39% | 11.1% |
| 5 | -0.63 | 0.41 | -0.78% | 1.04% | 8.2% |
| 10 | -0.41 | 0.48 | -0.48% | 0.78% | 6.2% |
| 20 | -0.16 | 0.58 | -0.17% | 0.58% | 4.6% |
| 40 | -0.02 | 0.60 | -0.02% | 0.44% | 3.5% |
| 60 | -0.07 | 0.50 | -0.08% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.52 | 0.52 | 0.48 | 0.48 | 0.45 | 0.44 | 0.47 | 0.47 | 0.47 | 0.44 | 0.43 | 0.47 | 0.47 | 0.53 | 0.53 | 0.50 | 0.52 | 0.51 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.67 | 2.54 | 1.79 | 0.59 | -1.95 | 2.54 | 1.79 |
| 2013 | 0.63 | 0.87 | 0.09 | 0.41 | -2.30 | 0.87 | 0.09 |
| 2014 | 0.93 | 1.33 | 0.53 | 0.30 | -2.23 | 1.33 | 0.53 |
| 2015 | 0.99 | -0.12 | -0.82 | 0.74 | -1.37 | -0.12 | -0.82 |
| 2016 | -0.16 | 1.81 | 1.06 | 1.24 | -0.66 | 1.81 | 1.06 |
| 2017 | 0.32 | -0.74 | -1.55 | 0.23 | -2.34 | -0.74 | -1.55 |
| 2018 | 0.60 | 0.71 | 0.03 | 0.40 | -1.61 | 0.71 | 0.03 |
| 2019 | 0.42 | 0.90 | 0.28 | 2.39 | 0.50 | 0.90 | 0.28 |
| 2020 | 0.58 | -0.03 | -0.47 | -0.31 | -1.62 | -0.03 | -0.47 |
| 2021 | 0.37 | -0.06 | -0.52 | -0.09 | -1.15 | -0.06 | -0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.60

- Top 1% of name-days: -5% of the gross P&L (14% of the absolute contributions); top 10 names: -77%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 0.63% against 0.67%).
- Against the market: long side 0.43% a year (Sharpe 0.40), short side 0.26% (Sharpe 0.19; positive = its names lagged the market); long share 62%. Raw: long 8.28%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 0.43% | 0.76 | 0.27 |
| mid | 17% | 0.11% | 0.17 | 0.33 |
| high | 19% | 0.12% | 0.18 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| W@2014-10-02 | W | -0.086% | -13.0% | 1574 |
| MARA@2014-07-28 | MARA | -0.064% | -9.6% | 251 |
| PEGA@2004-01-02 | PEGA | -0.051% | -7.6% | 2517 |
| MTD@2004-01-02 | MTD | -0.048% | -7.2% | 2517 |
| GME@2004-01-02 | GME | -0.047% | -7.1% | 2285 |
| CRM@2004-06-23 | CRM | -0.047% | -7.0% | 2517 |
| SNPS@2004-01-02 | SNPS | -0.045% | -6.7% | 2517 |
| Z@2011-07-20 | Z | -0.043% | -6.4% | 2391 |
| EL@2004-01-02 | EL | -0.042% | -6.3% | 2517 |
| NEWR@2014-12-12 | NEWR | -0.041% | -6.1% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.00436 | 42.4% | -0.1849% | -2.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00169 | 103.9% | -0.1756% | -2.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00200 | -87.3% | 0.1748% | 2.6% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00150 | 95.2% | -0.1430% | -2.1% |  |
| 2019-02-22 | W@2014-10-02 | W | -0.00481 | 27.9% | -0.1341% | -2.0% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | -0.00259 | -50.7% | 0.1315% | 2.0% |  |
| 2020-04-06 | W@2014-10-02 | W | -0.00306 | 41.2% | -0.1260% | -1.9% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00155 | 78.7% | -0.1224% | -1.8% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | -0.00381 | 31.8% | -0.1213% | -1.8% |  |
| 2012-08-02 | ELLI@2011-04-15 | ELLI | -0.00458 | 26.3% | -0.1203% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: -77% of the gross P&L (21% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 0.71% against 0.68%).
- Against the market: long side -0.02% a year (Sharpe -0.01), short side 0.71% (Sharpe 0.37; positive = its names lagged the market); long share -2%. Raw: long 7.85%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | 0.60% | 0.81 | 0.25 |
| mid | 33% | 0.23% | 0.26 | 0.32 |
| high | -22% | -0.15% | -0.15 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.097% | -14.2% | 2285 |
| IPAR@2004-01-02 | IPAR | -0.069% | -10.2% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.059% | 8.6% | 2517 |
| FDS@2004-01-02 | FDS | -0.056% | -8.2% | 2517 |
| NTRA@2015-07-02 | NTRA | -0.052% | -7.6% | 838 |
| RETA@2016-05-26 | RETA | 0.052% | 7.6% | 838 |
| ZFGN@2014-06-19 | ZFGN | 0.051% | 7.4% | 251 |
| GWRE@2012-01-25 | GWRE | -0.048% | -7.1% | 2245 |
| ATOS@2012-11-08 | ATOS | 0.047% | 6.9% | 21 |
| EIDX@2018-06-20 |  | 0.046% | 6.8% | 356 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00518 | 134.8% | -0.6987% | -10.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00526 | 92.7% | -0.4878% | -7.2% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00603 | 64.9% | -0.3910% | -5.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00517 | 67.9% | -0.3507% | -5.2% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | -0.00690 | -50.7% | 0.3497% | 5.2% |  |
| 2020-07-31 | PINS@2019-04-18 | PINS | -0.00934 | 36.1% | -0.3375% | -5.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00155 | 199.7% | -0.3090% | -4.6% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00491 | -60.0% | 0.2944% | 4.3% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00443 | 57.0% | 0.2525% | 3.7% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | -0.00504 | -48.7% | 0.2455% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.43 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **53,160**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
