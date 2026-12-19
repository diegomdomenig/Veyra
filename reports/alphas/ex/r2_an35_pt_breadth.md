# r2_an35_pt_breadth

Target-direction breadth (Benzinga analyst items, every row; anonymous rows count as one broker per company-session): over the last 42 sessions, R = brokers whose latest item raised the target (pt_dir +1), C = those whose latest item cut it; (R - C) / (R + C + 2) on the names with a live item; no position without one; gated z.

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -45% / 16% / 27% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 3.07 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | 0.0092 / 4.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 1.24% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.21% / 0.67% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.42 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.51 | 0.38 |
| residual Sharpe after momentum and reversal | 0.45 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.44 |
| rank IC x 100 | 0.32 | 0.46 |
| IC t-stat | 3.07 | 3.82 |
| P&L t-stat, gross, unsmoothed | 1.61 | 1.19 |
| Sharpe, gross, best-net half-life | 0.55 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.78 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.45** | 0.67 | 0.01 | 0.80 |
| unsmoothed (h0) | 0.51 | 0.47 | 0.47 | -0.07 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.16 | 0.04 | -0.03 | -0.04 | 0.83 | -0.03 | 0.36 | 0.20 | -0.39 | -0.33 | -0.29 | -0.26 | 0.28 | 0.78 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.51 | -0.06% | 1.26% | 10.0% |
| 2 | 0.02 | 0.42 | 0.05% | 0.91% | 7.2% |
| 5 | 0.04 | 0.39 | 0.13% | 0.76% | 6.0% |
| 10 | 0.09 | 0.39 | 0.27% | 0.64% | 5.1% |
| 20 | 0.18 | 0.43 | 0.55% | 0.52% | 4.1% |
| 40 | 0.30 | 0.50 | 0.98% | 0.42% | 3.4% |
| 60 | 0.36 | 0.55 | 1.24% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.31 | 0.32 | 0.34 | 0.33 | 0.34 | 0.32 | 0.29 | 0.28 | 0.28 | 0.28 | 0.26 | 0.28 | 0.29 | 0.30 | 0.31 | 0.33 | 0.33 | 0.32 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.18 | -0.03 | -0.16 | -0.81 | 0.18 | -0.03 |
| 2013 | 0.75 | 1.50 | 1.23 | 2.00 | 1.23 | 1.50 | 1.23 |
| 2014 | 0.10 | 1.03 | 0.70 | 1.48 | 0.70 | 1.03 | 0.70 |
| 2015 | 0.30 | 1.04 | 0.82 | 1.46 | 0.82 | 1.04 | 0.82 |
| 2016 | -0.20 | -0.86 | -1.13 | -1.43 | -2.12 | -0.86 | -1.13 |
| 2017 | -0.32 | 0.69 | 0.45 | 1.19 | 0.65 | 0.69 | 0.45 |
| 2018 | 0.60 | 1.06 | 0.87 | 0.79 | 0.23 | 1.06 | 0.87 |
| 2019 | 0.21 | -0.75 | -0.91 | -0.57 | -1.08 | -0.75 | -0.91 |
| 2020 | 0.61 | 0.59 | 0.47 | 0.19 | -0.15 | 0.59 | 0.47 |
| 2021 | 1.00 | 1.51 | 1.35 | 0.97 | 0.49 | 1.51 | 1.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: -45% of the gross P&L (16% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.77% against 1.87%).
- Against the market: long side 1.21% a year (Sharpe 0.54), short side 0.67% (Sharpe 0.38; positive = its names lagged the market); long share 64%. Raw: long 9.07%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.22% | 0.30 | 0.18 |
| mid | 34% | 0.63% | 0.53 | 0.31 |
| high | 54% | 1.02% | 0.42 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INHX@2004-06-04 |  | 0.079% | 4.2% | 40 |
| SQ@2015-11-19 | SQ | 0.075% | 4.0% | 1279 |
| NFLX@2004-01-02 | NFLX | 0.066% | 3.5% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.066% | 3.5% | 2517 |
| AMD@2004-01-02 | AMD | 0.062% | 3.3% | 1532 |
| ESPR@2013-06-26 | ESPR | 0.058% | 3.1% | 1762 |
| ZYNE@2015-08-05 | ZYNE | -0.057% | -3.0% | 632 |
| AMZN@2004-01-02 | AMZN | 0.056% | 3.0% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.056% | 3.0% | 1407 |
| RNG@2013-09-27 | RNG | 0.051% | 2.7% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00539 | 140.1% | 0.7550% | 4.0% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00516 | 72.7% | 0.3753% | 2.0% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00419 | 71.9% | -0.3014% | -1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00198 | 145.0% | 0.2877% | 1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00147 | 171.6% | -0.2529% | -1.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00229 | 87.7% | -0.2012% | -1.1% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00245 | 78.6% | -0.1924% | -1.0% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.00370 | 50.0% | -0.1851% | -1.0% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00520 | -35.5% | 0.1847% | 1.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00188 | 97.6% | -0.1839% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: -5% of the gross P&L (14% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.34% against 1.44%).
- Against the market: long side 1.21% a year (Sharpe 0.62), short side 0.22% (Sharpe 0.12; positive = its names lagged the market); long share 85%. Raw: long 9.09%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.22% | 0.30 | 0.15 |
| mid | 30% | 0.43% | 0.37 | 0.30 |
| high | 55% | 0.80% | 0.38 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.095% | 6.6% | 2493 |
| NFLX@2004-01-02 | NFLX | 0.091% | 6.3% | 2505 |
| ZYNE@2015-08-05 | ZYNE | -0.079% | -5.5% | 481 |
| KITE@2014-06-20 |  | 0.070% | 4.8% | 543 |
| AMD@2004-01-02 | AMD | 0.068% | 4.7% | 1525 |
| FSLR@2006-11-17 | FSLR | 0.061% | 4.2% | 2291 |
| FL@2004-01-02 | FL | 0.058% | 4.0% | 2290 |
| SOLR@2008-07-24 |  | 0.056% | 3.9% | 442 |
| INHX@2004-06-04 |  | 0.051% | 3.5% | 40 |
| MNK@2013-07-01 | MNK | 0.050% | 3.5% | 1009 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.01210 | 52.5% | -0.6354% | -4.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00349 | 140.1% | 0.4889% | 3.4% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.01325 | -34.1% | -0.4515% | -3.1% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.01470 | 28.0% | 0.4115% | 2.9% |  |
| 2017-08-18 | FL@2004-01-02 | FL | -0.01170 | -27.9% | 0.3267% | 2.3% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00914 | -35.5% | 0.3244% | 2.2% |  |
| 2017-08-04 | CARA@2014-01-31 | CARA | -0.01372 | 22.9% | -0.3136% | -2.2% |  |
| 2017-08-03 | SEDG@2015-03-26 | SEDG | 0.01384 | 20.8% | 0.2876% | 2.0% |  |
| 2017-08-03 | CENX@2004-01-02 | CENX | 0.01373 | -20.4% | -0.2797% | -1.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00278 | -92.8% | 0.2576% | 1.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.34 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **92,423**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
