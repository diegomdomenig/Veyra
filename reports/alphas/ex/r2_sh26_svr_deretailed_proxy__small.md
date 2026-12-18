# r2_sh26_svr_deretailed_proxy__small

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; w = 10, traded in the less liquid half only (63-session dollar volume through t-1; the catalogue: the gain over SH9 should be largest here).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.00 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.35 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.55 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 15% / 4% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.83 |
| IC t-stat (Newey-West, 10 lags) | -2.61 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -2.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -1.40 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 6.1% |
| cost-model cost a year | 2.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / -0.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.00 | -0.01 |
| residual Sharpe after momentum and reversal | 0.35 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.45 |
| rank IC x 100 | -0.12 | -0.13 |
| IC t-stat | -2.61 | -2.78 |
| P&L t-stat, gross, unsmoothed | 0.00 | -0.02 |
| Sharpe, gross, best-net half-life | 0.40 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.35** | 0.02 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.00 | -0.02 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.12 | 0.01 | 0.04 | -0.03 | 0.06 | 0.03 | -0.06 | -0.01 | 0.04 | -0.04 | -0.08 | -0.05 | -0.03 | 0.04 | 0.04 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.20 | 0.00 | -3.40% | 3.15% | 25.0% |
| 2 | -1.34 | 0.07 | -2.07% | 1.93% | 15.3% |
| 5 | -0.91 | 0.21 | -1.41% | 1.49% | 11.8% |
| 10 | -0.65 | 0.29 | -1.00% | 1.20% | 9.6% |
| 20 | -0.48 | 0.31 | -0.76% | 0.99% | 7.9% |
| 40 | -0.32 | 0.36 | -0.51% | 0.84% | 6.6% |
| 60 | -0.22 | 0.40 | -0.36% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.12 | -0.12 | -0.07 | -0.05 | -0.04 | -0.02 | -0.01 | -0.01 | -0.02 | -0.02 | -0.01 | 0.01 | 0.02 | 0.04 | 0.05 | 0.08 | 0.09 | 0.08 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.44 | -0.47 | -1.18 | -0.08 | -2.90 | -0.47 | -1.18 |
| 2013 | -0.17 | -0.08 | -0.84 | -1.36 | -4.45 | -0.08 | -0.84 |
| 2014 | 0.23 | 2.25 | 1.60 | 2.28 | -0.52 | 2.25 | 1.60 |
| 2015 | 0.20 | 0.48 | -0.25 | 0.35 | -1.94 | 0.48 | -0.25 |
| 2016 | -0.25 | -1.06 | -1.69 | 0.02 | -2.24 | -1.06 | -1.69 |
| 2017 | 0.09 | -0.26 | -0.91 | 1.41 | -1.00 | -0.26 | -0.91 |
| 2018 | -0.37 | 1.22 | 0.58 | -0.16 | -2.33 | 1.22 | 0.58 |
| 2019 | -0.14 | 0.23 | -0.36 | -1.28 | -3.25 | 0.23 | -0.36 |
| 2020 | -0.25 | 1.56 | 1.08 | -0.20 | -1.69 | 1.56 | 1.08 |
| 2021 | -0.09 | -0.26 | -0.83 | -0.53 | -2.59 | -0.26 | -0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: 1% of the gross P&L (15% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 0.85% against 0.66%).
- Against the market: long side 0.90% a year (Sharpe 0.48), short side -0.24% (Sharpe -0.12; positive = its names lagged the market); long share 137%. Raw: long 8.77%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | -0.15% | -0.11 | 0.61 |
| mid | 107% | 0.70% | 0.68 | 0.38 |
| high | 16% | 0.11% | 0.64 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.081% | -12.3% | 1535 |
| MRTX@2013-07-15 | MRTX | -0.080% | -12.1% | 1034 |
| CMTL@2004-01-02 | CMTL | 0.055% | 8.3% | 2517 |
| PARR@2014-07-22 | PARR | -0.054% | -8.2% | 549 |
| HEES@2006-01-31 | HEES | 0.052% | 7.8% | 2373 |
| OSTK@2004-01-02 | OSTK | 0.051% | 7.8% | 1885 |
| DVAX@2004-02-19 | DVAX | 0.050% | 7.6% | 884 |
| CRAY@2004-01-02 |  | -0.049% | -7.5% | 1619 |
| NBR@2004-01-02 | NBR | 0.043% | 6.5% | 318 |
| RCPT@2013-05-09 |  | 0.043% | 6.5% | 298 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00233 | 193.5% | -0.4517% | -6.9% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00411 | 92.4% | -0.3795% | -5.8% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00381 | 86.9% | -0.3314% | -5.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00188 | 171.6% | -0.3217% | -4.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00221 | 130.0% | 0.2876% | 4.4% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.00549 | 52.4% | -0.2874% | -4.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00232 | 121.7% | -0.2827% | -4.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00158 | 172.2% | -0.2719% | -4.1% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00363 | 71.6% | 0.2600% | 3.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00225 | 114.4% | 0.2569% | 3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.00

- Top 1% of name-days: 9949% of the gross P&L (11% of the absolute contributions); top 10 names: -8207%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.32% against 0.00%).
- Against the market: long side 0.54% a year (Sharpe 0.27), short side -0.55% (Sharpe -0.27; positive = its names lagged the market); long share -7196%. Raw: long 8.43%, short -8.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13590% | -0.29% | -0.22 | 0.65 |
| mid | 13157% | 0.28% | 0.29 | 0.35 |
| high | 533% | 0.01% | 0.35 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| YELL@2004-01-02 | YRCW | -0.081% | -3810.9% | 1347 |
| ZGNX@2010-11-23 | ZGNX | -0.078% | -3673.2% | 1297 |
| MGNX@2013-10-10 | MGNX | -0.065% | -3042.5% | 1620 |
| HEES@2006-01-31 | HEES | 0.058% | 2727.1% | 2373 |
| CTMX@2015-10-08 | CTMX | -0.057% | -2655.7% | 907 |
| ZONA@2004-01-02 | RPRX | 0.051% | 2415.7% | 635 |
| SNTA@2007-02-06 | MDGL | -0.049% | -2313.0% | 1009 |
| FLXN@2014-02-12 |  | -0.047% | -2185.6% | 1140 |
| CDIS@2004-01-02 | HLX | 0.046% | 2182.8% | 1610 |
| ENSG@2007-11-09 | ENSG | 0.046% | 2148.3% | 2508 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00258 | 230.9% | -0.5956% | -2800.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00205 | 193.5% | -0.3966% | -1864.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00187 | 146.0% | -0.2725% | -1280.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00223 | 119.6% | -0.2672% | -1256.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00152 | 171.6% | -0.2602% | -1223.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00168 | 130.4% | -0.2195% | -1032.0% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00246 | 86.9% | 0.2134% | 1002.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00210 | 101.1% | 0.2119% | 996.1% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00230 | -85.4% | -0.1964% | -923.3% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00204 | 92.4% | -0.1888% | -887.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.11 | -0.61 |

## Trials

Trials in this window, every evaluation counted: **64,388**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
