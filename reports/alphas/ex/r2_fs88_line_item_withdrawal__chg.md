# r2_fs88_line_item_withdrawal__chg

Any change of the line set negative: minus the weights of withdrawn and of new lines over the last 126 sessions.

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.72 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.74 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -151% / 20% / -71% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.19 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | 0.0016 / 0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.08% / 1.21% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.72 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.43 | 0.38 |
| residual Sharpe after momentum and reversal | 0.72 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.76 |
| rank IC x 100 | -0.03 | -0.13 |
| IC t-stat | -0.19 | -0.95 |
| P&L t-stat, gross, unsmoothed | 1.33 | 1.19 |
| Sharpe, gross, best-net half-life | 0.68 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.68 | **0.72** | 0.03 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.43 | 0.49 | 0.01 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.03 | -0.01 | 0.01 | -0.04 | -0.07 | 0.08 | 0.08 | 0.10 | 0.06 | -0.04 | -0.06 | -0.02 | -0.05 | -0.06 | 0.04 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.43 | 0.02% | 0.49% | 3.9% |
| 2 | 0.01 | 0.38 | 0.02% | 0.40% | 3.2% |
| 5 | 0.06 | 0.40 | 0.11% | 0.37% | 2.9% |
| 10 | 0.10 | 0.43 | 0.18% | 0.34% | 2.7% |
| 20 | 0.21 | 0.53 | 0.36% | 0.32% | 2.5% |
| 40 | 0.30 | 0.62 | 0.51% | 0.29% | 2.3% |
| 60 | 0.37 | 0.68 | 0.61% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.02 | -0.04 | -0.06 | -0.05 | -0.08 | -0.08 | -0.06 | -0.10 | -0.13 | -0.13 | -0.12 | -0.13 | -0.12 | -0.15 | -0.16 | -0.15 | -0.16 | -0.15 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.96 | 0.13 | -0.04 | -0.02 | -0.23 | 0.13 | -0.04 |
| 2013 | 0.15 | 1.02 | 0.83 | 0.67 | 0.36 | 1.02 | 0.83 |
| 2014 | 0.61 | 0.43 | 0.06 | -0.07 | -0.64 | 0.43 | 0.06 |
| 2015 | -0.37 | 3.28 | 2.85 | 2.26 | 1.79 | 3.28 | 2.85 |
| 2016 | -0.24 | -0.73 | -1.09 | -1.62 | -2.03 | -0.73 | -1.09 |
| 2017 | 0.39 | 1.08 | 0.71 | 0.80 | 0.30 | 1.08 | 0.71 |
| 2018 | 0.05 | 1.55 | 1.16 | 0.97 | 0.52 | 1.55 | 1.16 |
| 2019 | -0.16 | -1.10 | -1.49 | -0.66 | -1.17 | -1.10 | -1.49 |
| 2020 | 0.10 | 0.52 | 0.18 | 0.31 | -0.08 | 0.52 | 0.18 |
| 2021 | -0.34 | 1.05 | 0.69 | 1.71 | 1.26 | 1.05 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.68

- Top 1% of name-days: -151% of the gross P&L (20% of the absolute contributions); top 10 names: -71%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.19% against 1.13%).
- Against the market: long side -0.08% a year (Sharpe -0.08), short side 1.21% (Sharpe 0.70; positive = its names lagged the market); long share -7%. Raw: long 7.58%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.62% | 0.61 | 0.27 |
| mid | 24% | 0.26% | 0.21 | 0.31 |
| high | 21% | 0.24% | 0.26 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNXLD@2010-12-10 | UNXL | 0.250% | 22.2% | 381 |
| GOOG@2004-08-19 | GOOG | -0.176% | -15.6% | 841 |
| YHOO@2004-01-02 | AABA | -0.161% | -14.3% | 1285 |
| ITT@2004-01-02 | ITT | -0.131% | -11.7% | 2375 |
| ICUI@2004-01-02 | ICUI | -0.119% | -10.6% | 2375 |
| CRR@2004-01-02 | CRR | -0.119% | -10.6% | 1579 |
| SKS@2004-01-02 |  | -0.098% | -8.7% | 340 |
| MRO@2004-01-02 | MRO | -0.086% | -7.6% | 2312 |
| WMB@2004-01-02 | WMB | -0.083% | -7.3% | 2375 |
| PTCT@2013-06-20 | PTCT | -0.081% | -7.2% | 1826 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-05-17 | UNXLD@2010-12-10 | UNXL | -0.03303 | -26.0% | 0.8585% | 7.6% |  |
| 2013-05-31 | UNXLD@2010-12-10 | UNXL | -0.03134 | -23.1% | 0.7241% | 6.4% |  |
| 2013-07-08 | UNXLD@2010-12-10 | UNXL | -0.02975 | 16.1% | -0.4790% | -4.3% |  |
| 2012-08-03 | ITT@2004-01-02 | ITT | -0.04098 | 11.5% | -0.4711% | -4.2% |  |
| 2013-10-31 | CRR@2004-01-02 | CRR | -0.01645 | 28.3% | -0.4659% | -4.1% |  |
| 2013-01-31 | CBT@2004-01-02 | CBT | -0.03555 | -12.9% | 0.4576% | 4.1% |  |
| 2012-11-13 | AKS@2004-01-02 | AKS | -0.02449 | -17.6% | 0.4306% | 3.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00358 | 120.1% | -0.4299% | -3.8% |  |
| 2013-05-08 | ICUI@2004-01-02 | ICUI | -0.03348 | 12.7% | -0.4236% | -3.8% |  |
| 2013-11-08 | UNXLD@2010-12-10 | UNXL | -0.02130 | -19.4% | 0.4130% | 3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: -412% of the gross P&L (23% of the absolute contributions); top 10 names: -83%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.85% against 0.74%).
- Against the market: long side 0.20% a year (Sharpe 0.21), short side 0.55% (Sharpe 0.29; positive = its names lagged the market); long share 27%. Raw: long 7.68%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 0.52% | 0.46 | 0.27 |
| mid | 25% | 0.19% | 0.15 | 0.30 |
| high | 6% | 0.04% | 0.04 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRO@2004-01-02 | MRO | -0.146% | -19.7% | 2245 |
| UNXLD@2010-12-10 | UNXL | 0.120% | 16.1% | 381 |
| PTCT@2013-06-20 | PTCT | -0.118% | -15.8% | 1826 |
| GOOG@2004-08-19 | GOOG | -0.112% | -15.0% | 774 |
| CRR@2004-01-02 | CRR | -0.097% | -13.1% | 1512 |
| TSRO@2012-06-28 |  | -0.094% | -12.6% | 1407 |
| CBT@2004-01-02 | CBT | -0.086% | -11.5% | 2308 |
| ICUI@2004-01-02 | ICUI | -0.085% | -11.4% | 2308 |
| WFR@2004-01-02 | SUNE | 0.080% | 10.8% | 671 |
| PXD@2004-01-02 | PXD | -0.078% | -10.5% | 2308 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-05-17 | UNXLD@2010-12-10 | UNXL | -0.02364 | -26.0% | 0.6146% | 8.3% |  |
| 2013-05-31 | UNXLD@2010-12-10 | UNXL | -0.02370 | -23.1% | 0.5475% | 7.4% |  |
| 2012-08-03 | ITT@2004-01-02 | ITT | -0.04108 | 11.5% | -0.4722% | -6.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00273 | 171.6% | -0.4689% | -6.3% |  |
| 2013-09-05 | KDN@2004-01-02 | KDN | -0.01979 | 22.9% | -0.4522% | -6.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00482 | 88.3% | -0.4261% | -5.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00443 | -87.3% | 0.3867% | 5.2% | yes |
| 2013-07-08 | UNXLD@2010-12-10 | UNXL | -0.02330 | 16.1% | -0.3751% | -5.0% |  |
| 2014-02-18 | FRX@2004-01-02 | FRX | -0.01325 | 27.5% | -0.3647% | -4.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00421 | 83.0% | -0.3491% | -4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.10 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **49,996**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
