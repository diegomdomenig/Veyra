# r2_an78_sr_defended_drop__large

As main, ranks 1-1,000 only (market cap at t-1).

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.29** |
| Sharpe, gross, unsmoothed | -0.61 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.53 / -0.65 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.29 / -0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 24% / 3% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.93 |
| IC t-stat (Newey-West, 10 lags) | -2.96 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0078 / -2.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -1.39% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.23% / -0.50% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.29 | -0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.61 | -0.44 |
| residual Sharpe after momentum and reversal | -0.53 | -0.31 |
| Sharpe, gross, returns clipped at ±30% | -0.29 | -0.21 |
| rank IC x 100 | -0.12 | -0.06 |
| IC t-stat | -2.96 | -1.33 |
| P&L t-stat, gross, unsmoothed | -1.89 | -1.38 |
| Sharpe, gross, best-net half-life | -0.29 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 | -0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.29 | **-0.53** | 0.23 | 0.03 | 0.18 |
| unsmoothed (h0) | -0.61 | -0.65 | 0.18 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | 0.24 | -0.05 | 0.04 | 0.06 | 0.40 | -0.05 | 0.25 | -0.03 | -0.25 | -0.22 | -0.26 | -0.25 | 0.18 | 0.24 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.39 | -0.61 | -7.77% | 4.17% | 33.1% |
| 2 | -1.13 | -0.64 | -6.06% | 2.41% | 19.1% |
| 5 | -0.92 | -0.52 | -4.30% | 1.61% | 12.7% |
| 10 | -0.75 | -0.41 | -2.91% | 1.07% | 8.5% |
| 20 | -0.60 | -0.31 | -1.98% | 0.72% | 5.7% |
| 40 | -0.58 | -0.31 | -1.59% | 0.49% | 3.9% |
| 60 | -0.55 | -0.29 | -1.39% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.07 | -0.11 | -0.03 | -0.02 | -0.03 | -0.04 | -0.04 | -0.04 | -0.06 | -0.04 | -0.05 | -0.03 | -0.01 | -0.01 | -0.04 | -0.03 | -0.03 | -0.02 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | -0.74 | -1.00 | -0.26 | -1.10 | -0.74 | -1.00 |
| 2013 | 0.04 | -0.66 | -1.01 | -0.72 | -1.66 | -0.66 | -1.01 |
| 2014 | -0.19 | 0.60 | 0.26 | -0.80 | -1.58 | 0.60 | 0.26 |
| 2015 | -0.01 | -1.07 | -1.30 | -0.94 | -1.60 | -1.07 | -1.30 |
| 2016 | -0.27 | -1.14 | -1.42 | -0.27 | -1.14 | -1.14 | -1.42 |
| 2017 | -0.15 | -1.25 | -1.57 | 0.03 | -0.97 | -1.25 | -1.57 |
| 2018 | -0.14 | 1.39 | 1.13 | -0.23 | -1.17 | 1.39 | 1.13 |
| 2019 | -0.24 | -0.54 | -0.78 | -1.09 | -1.83 | -0.54 | -0.78 |
| 2020 | -0.10 | 0.12 | -0.13 | -0.48 | -1.05 | 0.12 | -0.13 |
| 2021 | -0.13 | 0.11 | -0.10 | -1.08 | -1.73 | 0.11 | -0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.29

- Top 1% of name-days: 54% of the gross P&L (24% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -0.71% against -0.73%).
- Against the market: long side -0.23% a year (Sharpe -0.09), short side -0.50% (Sharpe -0.21; positive = its names lagged the market); long share 32%. Raw: long 7.64%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | -0.12% | -0.23 | 0.04 |
| mid | 86% | -0.63% | -0.49 | 0.26 |
| high | -3% | 0.02% | 0.01 | 0.70 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.182% | -25.0% | 2502 |
| GPRO@2014-06-26 | GPRO | -0.181% | 24.9% | 981 |
| LF@2004-01-02 | LF | -0.125% | 17.2% | 604 |
| ENDP@2004-01-02 | ENDP | -0.120% | 16.5% | 1865 |
| PBYI@2012-10-19 | PBYI | -0.119% | 16.3% | 1594 |
| WDAY@2012-10-12 | WDAY | 0.119% | -16.3% | 1722 |
| CSTM@2013-05-23 | CSTM | 0.118% | -16.3% | 449 |
| CRM@2004-06-23 | CRM | 0.112% | -15.5% | 2517 |
| WFR@2004-01-02 | SUNE | -0.110% | 15.1% | 97 |
| IMMU@2004-01-02 |  | 0.100% | -13.7% | 467 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00538 | 98.0% | 0.5272% | -7.3% |  |
| 2021-01-08 | AVII@2004-01-02 | SRPT | -0.01009 | -51.3% | 0.5177% | -7.1% |  |
| 2020-01-29 | I@2013-04-18 | I | 0.01635 | -30.4% | -0.4970% | 6.8% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | -0.00933 | 46.6% | -0.4349% | 6.0% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | -0.00621 | 66.3% | -0.4118% | 5.7% |  |
| 2013-09-09 | MOLX@2004-01-02 | MOLX | -0.01297 | 31.7% | -0.4107% | 5.7% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.02161 | 18.5% | -0.4006% | 5.5% |  |
| 2018-01-24 | PBYI@2012-10-19 | PBYI | 0.01257 | -28.8% | -0.3622% | 5.0% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | 0.00903 | -39.2% | -0.3539% | 4.9% |  |
| 2014-06-02 | OIS@2004-01-02 | OIS | -0.00820 | -42.7% | 0.3503% | -4.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.61

- Top 1% of name-days: 52% of the gross P&L (14% of the absolute contributions); top 10 names: -53%.
- Returns clipped at ±30%: gross Sharpe -0.61 (return a year -3.38% against -3.39%).
- Against the market: long side -2.35% a year (Sharpe -0.46), short side -1.02% (Sharpe -0.22; positive = its names lagged the market); long share 70%. Raw: long 4.07%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | -0.12% | -0.07 | 0.03 |
| mid | 71% | -2.41% | -0.75 | 0.19 |
| high | 26% | -0.87% | -0.18 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MDV@2006-03-15 | MDVN | 0.392% | -11.6% | 61 |
| MRVL@2004-01-02 | MRVL | 0.374% | -11.0% | 194 |
| GRS@2004-01-02 | AUQ | -0.347% | 10.2% | 65 |
| PCTY@2014-03-19 | PCTY | -0.328% | 9.7% | 56 |
| EBAY@2004-01-02 | EBAY | 0.313% | -9.2% | 371 |
| RHAT@2004-01-02 | RHT | 0.308% | -9.1% | 167 |
| ADBE@2004-01-02 | ADBE | 0.301% | -8.9% | 189 |
| FSLR@2006-11-17 | FSLR | 0.279% | -8.2% | 233 |
| DRI@2004-01-02 | DRI | 0.259% | -7.6% | 66 |
| FFIV@2004-01-02 | FFIV | 0.259% | -7.6% | 243 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-18 | ALGN@2004-01-02 | ALGN | -0.08784 | 26.2% | -2.3044% | 6.8% |  |
| 2015-07-24 | BIIB@2004-01-02 | BIIB | 0.10402 | -22.1% | -2.2968% | 6.8% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | 0.03575 | -51.9% | -1.8535% | 5.5% |  |
| 2019-01-18 | IMMU@2004-01-02 | IMMU | -0.07000 | -26.4% | 1.8496% | -5.5% |  |
| 2016-03-15 | ENDP@2004-01-02 | ENDP | 0.07383 | -22.6% | -1.6685% | 4.9% |  |
| 2020-04-29 | SNX@2004-01-02 | SNX | 0.16966 | 9.0% | 1.5189% | -4.5% |  |
| 2012-09-13 | GRS@2004-01-02 | AUQ | -0.17695 | 8.2% | -1.4494% | 4.3% |  |
| 2015-12-15 | QURE@2014-02-05 | QURE | 0.13360 | 10.3% | 1.3803% | -4.1% |  |
| 2018-02-01 | EBAY@2004-01-02 | EBAY | 0.09945 | 13.8% | 1.3748% | -4.1% |  |
| 2012-09-20 | LF@2004-01-02 | LF | 0.17519 | -7.8% | -1.3653% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.21 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **94,033**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
