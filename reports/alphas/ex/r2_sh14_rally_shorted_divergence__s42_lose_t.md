# r2_sh14_rally_shorted_divergence__s42_lose_t

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (42, 168): among the bottom fifth of RR_42 / sigma only, score -T (mirror; gated).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.63** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.56 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.73 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 18% / 27% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.40 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 0.81% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.61 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.07 | -0.11 |
| residual Sharpe after momentum and reversal | 0.56 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.71 |
| rank IC x 100 | 0.06 | 0.08 |
| IC t-stat | 1.40 | 1.70 |
| P&L t-stat, gross, unsmoothed | -0.22 | -0.35 |
| Sharpe, gross, best-net half-life | 0.63 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.63 | **0.56** | 0.06 | 0.01 | 0.03 |
| unsmoothed (h0) | -0.07 | -0.05 | 0.02 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | 0.03 | -0.05 | 0.02 | -0.01 | 0.13 | -0.06 | -0.00 | 0.11 | -0.07 | -0.05 | -0.09 | -0.04 | 0.06 | 0.06 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.16 | -0.07 | -5.27% | 4.84% | 38.4% |
| 2 | -0.98 | 0.11 | -2.19% | 2.18% | 17.3% |
| 5 | -0.55 | 0.24 | -1.15% | 1.40% | 11.1% |
| 10 | -0.34 | 0.30 | -0.66% | 0.99% | 7.8% |
| 20 | -0.15 | 0.37 | -0.28% | 0.69% | 5.5% |
| 40 | 0.09 | 0.55 | 0.14% | 0.50% | 4.0% |
| 60 | 0.19 | 0.63 | 0.29% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.09 | 0.10 | 0.11 | 0.12 | 0.12 | 0.10 | 0.10 | 0.08 | 0.12 | 0.09 | 0.12 | 0.12 | 0.13 | 0.13 | 0.13 | 0.12 | 0.08 | 0.14 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.17 | 0.69 | 0.39 | -1.84 | 1.17 | 0.69 |
| 2013 | 0.29 | -0.85 | -1.41 | 0.48 | -2.14 | -0.85 | -1.41 |
| 2014 | 0.43 | 0.52 | 0.05 | 1.55 | -0.88 | 0.52 | 0.05 |
| 2015 | 0.01 | 0.01 | -0.45 | -0.76 | -2.94 | 0.01 | -0.45 |
| 2016 | 0.03 | 1.35 | 0.88 | 0.15 | -2.12 | 1.35 | 0.88 |
| 2017 | -0.08 | 0.45 | -0.03 | 0.36 | -1.83 | 0.45 | -0.03 |
| 2018 | -0.05 | -0.75 | -1.26 | -1.30 | -3.53 | -0.75 | -1.26 |
| 2019 | 0.10 | 1.53 | 1.09 | -0.06 | -2.17 | 1.53 | 1.09 |
| 2020 | 0.03 | 1.07 | 0.73 | -0.63 | -2.15 | 1.07 | 0.73 |
| 2021 | -0.17 | 1.10 | 0.70 | -0.37 | -2.29 | 1.10 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.63

- Top 1% of name-days: 37% of the gross P&L (18% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.06% against 0.98%).
- Against the market: long side 0.15% a year (Sharpe 0.09), short side 0.81% (Sharpe 0.43; positive = its names lagged the market); long share 15%. Raw: long 8.01%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.05% | 0.05 | 0.35 |
| mid | 52% | 0.51% | 0.50 | 0.34 |
| high | 42% | 0.41% | 0.54 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VNCE@2013-11-22 | VNCE | -0.067% | -6.8% | 153 |
| MGNX@2013-10-10 | MGNX | 0.059% | 6.0% | 1689 |
| CLVS@2011-11-16 | CLVS | 0.058% | 5.9% | 1869 |
| CWEI@2004-01-02 |  | 0.049% | 5.1% | 1340 |
| SGMS@2004-01-02 | SGMS | -0.048% | -4.9% | 2517 |
| GPRO@2014-06-26 | GPRO | 0.048% | 4.9% | 1127 |
| NIHD@2004-01-02 | NIHD | 0.047% | 4.8% | 420 |
| SSTK@2012-10-11 | SSTK | 0.040% | 4.1% | 1948 |
| ASF@2004-01-02 | NSP | 0.040% | 4.1% | 2517 |
| BETR@2015-08-05 |  | 0.038% | 3.9% | 325 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00216 | 230.9% | 0.4988% | 5.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00267 | 171.6% | -0.4574% | -4.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00350 | 130.0% | 0.4550% | 4.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00154 | 295.4% | -0.4544% | -4.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00282 | 109.7% | -0.3094% | -3.2% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00323 | 74.3% | -0.2397% | -2.5% |  |
| 2021-03-15 | SJR@2004-01-02 | SJR | 0.00555 | 41.4% | 0.2296% | 2.4% |  |
| 2015-09-04 | VNCE@2013-11-22 | VNCE | 0.00521 | -43.5% | -0.2266% | -2.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00178 | 119.6% | 0.2126% | 2.2% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00294 | 71.6% | 0.2105% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: 713% of the gross P&L (12% of the absolute contributions); top 10 names: -120%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.28% against -0.17%).
- Against the market: long side 1.40% a year (Sharpe 0.37), short side -1.58% (Sharpe -0.40; positive = its names lagged the market); long share -798%. Raw: long 9.26%, short -9.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 690% | -1.20% | -0.70 | 0.34 |
| mid | -257% | 0.45% | 0.27 | 0.34 |
| high | -333% | 0.58% | 0.47 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | 0.092% | -53.1% | 618 |
| APYw@2018-04-27 | APY | 0.089% | -51.4% | 126 |
| DPII@2004-01-02 | INFI | 0.080% | -46.2% | 294 |
| AIMT@2015-08-06 | AIMT | -0.074% | 42.8% | 215 |
| ADNT@2016-10-31 | ADNT | 0.072% | -41.8% | 286 |
| PBYI@2012-10-19 | PBYI | 0.072% | -41.5% | 668 |
| WXS@2005-02-16 | WEX | 0.071% | -40.9% | 528 |
| TDSC@2004-01-02 | DDD | -0.066% | 38.0% | 767 |
| KRYS@2017-09-20 | KRYS | -0.066% | 37.8% | 100 |
| TAL@2005-10-12 | TAL | -0.063% | 36.6% | 309 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00493 | 171.6% | -0.8462% | 48.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00507 | 130.0% | 0.6593% | -38.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00519 | 121.7% | -0.6309% | 36.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00403 | 130.4% | -0.5257% | 30.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00468 | 109.7% | -0.5129% | 29.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00503 | -85.4% | -0.4291% | 24.8% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00342 | 119.6% | 0.4086% | -23.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00422 | 95.9% | -0.4049% | 23.4% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00624 | -62.3% | -0.3889% | 22.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00230 | 168.1% | -0.3866% | 22.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.17 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **55,582**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
