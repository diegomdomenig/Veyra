# r2_fl31_voluntary_disclosure_abnormal__freq_v701

FL31 abnormal voluntary disclosure: (V - base) / sqrt(base + 1), V the firm's count of voluntary 8-Ks (items within 7.01, 9.01: Reg FD only; no earnings 2.02 within a session, no M&A event within 5 sessions before) known on rows t-W .. t-1, base its count over the 504 sessions before scaled to W; W = 63; only firms with a 7.01 base >= 1 (others neutral).

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.41 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -28% / 17% / -28% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.76 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 12% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.49% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.95% / 2.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.30 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.03 | -0.08 |
| residual Sharpe after momentum and reversal | 0.41 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.29 |
| rank IC x 100 | 0.03 | 0.03 |
| IC t-stat | 0.76 | 0.75 |
| P&L t-stat, gross, unsmoothed | -0.08 | -0.25 |
| Sharpe, gross, best-net half-life | 0.44 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.41** | 0.06 | -0.01 | 0.01 |
| unsmoothed (h0) | -0.03 | -0.07 | 0.04 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.05 | -0.03 | 0.03 | -0.02 | -0.05 | 0.07 | 0.03 | 0.07 | 0.10 | -0.05 | -0.09 | -0.02 | -0.05 | 0.11 | 0.03 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | -0.03 | -1.84% | 1.52% | 12.1% |
| 2 | -0.45 | 0.01 | -1.14% | 0.90% | 7.1% |
| 5 | -0.34 | 0.04 | -0.85% | 0.69% | 5.5% |
| 10 | -0.23 | 0.10 | -0.56% | 0.57% | 4.6% |
| 20 | -0.09 | 0.20 | -0.23% | 0.49% | 3.9% |
| 40 | 0.09 | 0.35 | 0.22% | 0.42% | 3.3% |
| 60 | 0.19 | 0.44 | 0.49% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.02 | 0.04 | 0.02 | 0.00 | 0.01 | 0.02 | 0.02 | 0.02 | 0.01 | 0.03 | 0.02 | 0.02 | 0.01 | 0.01 | 0.01 | -0.01 | -0.00 | 0.01 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.36 | 0.10 | 1.05 | 0.24 | 0.36 | 0.10 |
| 2013 | 0.02 | 0.14 | -0.15 | 0.03 | -0.78 | 0.14 | -0.15 |
| 2014 | 0.05 | 1.30 | 1.00 | 0.78 | -0.07 | 1.30 | 1.00 |
| 2015 | -0.10 | 0.92 | 0.70 | -0.29 | -1.03 | 0.92 | 0.70 |
| 2016 | 0.04 | 0.41 | 0.15 | -0.86 | -1.54 | 0.41 | 0.15 |
| 2017 | 0.06 | 0.33 | 0.10 | 0.55 | -0.19 | 0.33 | 0.10 |
| 2018 | 0.10 | 0.04 | -0.22 | -0.24 | -0.94 | 0.04 | -0.22 |
| 2019 | -0.01 | 0.43 | 0.17 | 0.47 | -0.27 | 0.43 | 0.17 |
| 2020 | 0.09 | 0.60 | 0.39 | -0.26 | -0.81 | 0.60 | 0.39 |
| 2021 | -0.01 | -0.09 | -0.33 | -0.94 | -1.54 | -0.09 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: -28% of the gross P&L (17% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.05% against 1.13%).
- Against the market: long side -0.95% a year (Sharpe -0.33), short side 2.04% (Sharpe 0.66; positive = its names lagged the market); long share -87%. Raw: long 6.93%, short -5.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.69% | 0.43 | 0.27 |
| mid | -76% | -0.86% | -0.47 | 0.30 |
| high | 115% | 1.30% | 0.63 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LCC@2005-09-27 | AAL | -0.172% | -15.3% | 2516 |
| DK@2006-05-04 | DK | -0.148% | -13.1% | 2451 |
| CINF@2004-01-02 | CINF | 0.137% | 12.1% | 2517 |
| ATKR@2016-06-10 | ATKR | 0.137% | 12.1% | 881 |
| JBLU@2004-01-02 | JBLU | -0.136% | -12.0% | 2299 |
| TXMD@2013-04-23 | TXMD | -0.135% | -12.0% | 719 |
| MPET@2004-01-02 | TELL | 0.132% | 11.7% | 432 |
| FBK@2016-09-16 | FBK | -0.130% | -11.5% | 442 |
| AKS@2004-01-02 | AKS | -0.127% | -11.2% | 881 |
| UAUA@2006-02-02 | UAL | 0.126% | 11.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-09-19 | QSC@2004-01-02 | QCOR | 0.01603 | -47.8% | -0.7670% | -6.8% |  |
| 2017-04-20 | OCN@2004-01-02 | OCN | -0.01177 | -53.9% | 0.6340% | 5.6% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | 0.01082 | 56.9% | 0.6154% | 5.5% |  |
| 2020-06-04 | LCC@2005-09-27 | AAL | 0.01487 | 41.1% | 0.6110% | 5.4% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.01165 | 52.1% | 0.6076% | 5.4% |  |
| 2012-09-24 | QSC@2004-01-02 | QCOR | 0.01546 | -36.7% | -0.5671% | -5.0% |  |
| 2020-03-24 | ADS@2004-01-02 | ADS | -0.01557 | 35.4% | -0.5518% | -4.9% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00730 | 72.7% | -0.5302% | -4.7% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.00937 | -55.7% | -0.5218% | -4.6% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | 0.01431 | 35.8% | 0.5122% | 4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 773% of the gross P&L (12% of the absolute contributions); top 10 names: 258%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.06% against -0.07%).
- Against the market: long side -1.52% a year (Sharpe -0.50), short side 1.43% (Sharpe 0.46; positive = its names lagged the market); long share 1640%. Raw: long 6.36%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -409% | 0.28% | 0.17 | 0.27 |
| mid | 1124% | -0.77% | -0.43 | 0.30 |
| high | -615% | 0.42% | 0.24 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DK@2006-05-04 | DK | -0.258% | 377.4% | 2451 |
| LCC@2005-09-27 | AAL | -0.222% | 324.2% | 2465 |
| SM@2004-01-02 | SM | 0.162% | -236.6% | 2030 |
| SPB@2010-03-18 | SPB | 0.138% | -202.2% | 1874 |
| CLB@2004-01-02 | CLB | -0.138% | 202.2% | 2363 |
| LINTA@2006-05-10 | QRTEA | 0.135% | -197.9% | 1623 |
| WNR@2006-01-19 |  | 0.132% | -192.7% | 1384 |
| CVI@2007-10-23 | CVI | -0.129% | 188.3% | 1068 |
| ZUMZ@2005-05-06 | ZUMZ | 0.128% | -187.6% | 1707 |
| DYN@2012-10-03 | DYN | -0.125% | 183.2% | 938 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.01167 | 66.2% | 0.7725% | -113.2% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.01057 | -61.3% | 0.6475% | -94.9% |  |
| 2020-03-24 | JBLU@2004-01-02 | JBLU | -0.01619 | 37.0% | -0.5993% | 87.8% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | 0.01012 | 56.9% | 0.5758% | -84.4% |  |
| 2012-09-19 | QSC@2004-01-02 | QCOR | 0.01183 | -47.8% | -0.5658% | 82.9% |  |
| 2020-03-13 | CVI@2007-10-23 | CVI | 0.01491 | 36.5% | 0.5441% | -79.7% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.00944 | 52.1% | 0.4922% | -72.1% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00753 | -64.1% | 0.4827% | -70.7% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | 0.01075 | -44.4% | -0.4780% | 70.0% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.00709 | 67.1% | 0.4760% | -69.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.07 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **32,328**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
