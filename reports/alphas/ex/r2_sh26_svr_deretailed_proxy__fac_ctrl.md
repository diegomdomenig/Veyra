# r2_sh26_svr_deretailed_proxy__fac_ctrl

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; Control: -M_10(Z_63(fac)), the removed facilitation part (the fitted value of the dsv regression) with q*'s sign (is it bullish, as the thesis says?).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.24 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.25 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 91% / 16% / -15% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.88 |
| IC t-stat (Newey-West, 10 lags) | -2.70 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0020 / -2.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 6.6% |
| cost-model cost a year | 2.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / -0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.31 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.11 | 0.13 |
| residual Sharpe after momentum and reversal | 0.24 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.32 |
| rank IC x 100 | -0.20 | -0.12 |
| IC t-stat | -2.70 | -1.16 |
| P&L t-stat, gross, unsmoothed | 0.33 | 0.41 |
| Sharpe, gross, best-net half-life | 0.23 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.23 | **0.24** | -0.11 | 0.07 | 0.09 |
| unsmoothed (h0) | 0.11 | -0.28 | 0.02 | 0.19 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.05 | -0.25 | 0.02 | -0.01 | -0.05 | -0.31 | -0.09 | -0.18 | 0.27 | 0.19 | 0.20 | 0.21 | 0.16 | -0.16 | 0.23 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.12 | 0.11 | -3.52% | 3.45% | 27.4% |
| 2 | -1.39 | -0.00 | -2.23% | 1.98% | 15.7% |
| 5 | -1.17 | -0.06 | -1.85% | 1.51% | 12.0% |
| 10 | -0.98 | -0.04 | -1.54% | 1.22% | 9.7% |
| 20 | -0.74 | 0.03 | -1.22% | 1.02% | 8.1% |
| 40 | -0.49 | 0.15 | -0.87% | 0.89% | 7.1% |
| 60 | -0.33 | 0.23 | -0.63% | 0.84% | 6.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.16 | -0.16 | -0.13 | -0.12 | -0.07 | -0.06 | -0.06 | -0.06 | -0.04 | -0.01 | -0.05 | -0.05 | -0.05 | -0.03 | -0.03 | -0.05 | -0.04 | -0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 1.53 | 0.68 | 0.29 | -3.25 | 1.53 | 0.68 |
| 2013 | 0.06 | 1.93 | 1.02 | 1.01 | -3.09 | 1.93 | 1.02 |
| 2014 | 0.20 | -0.61 | -1.34 | 1.72 | -1.19 | -0.61 | -1.34 |
| 2015 | -0.29 | -1.06 | -1.71 | -0.28 | -2.86 | -1.06 | -1.71 |
| 2016 | -0.72 | 1.03 | 0.31 | -1.05 | -3.62 | 1.03 | 0.31 |
| 2017 | -0.10 | 0.25 | -0.48 | 0.79 | -2.32 | 0.25 | -0.48 |
| 2018 | -0.04 | 1.05 | 0.36 | 0.05 | -2.92 | 1.05 | 0.36 |
| 2019 | -0.42 | -1.35 | -1.99 | -0.41 | -3.17 | -1.35 | -1.99 |
| 2020 | -0.73 | -1.15 | -1.45 | -0.83 | -1.89 | -1.15 | -1.45 |
| 2021 | 0.13 | 2.29 | 1.88 | 1.58 | -0.54 | 2.29 | 1.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.23

- Top 1% of name-days: 91% of the gross P&L (16% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.46% against 0.45%).
- Against the market: long side 0.60% a year (Sharpe 0.54), short side -0.11% (Sharpe -0.08; positive = its names lagged the market); long share 122%. Raw: long 8.43%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -55% | -0.25% | -0.21 | 0.34 |
| mid | 77% | 0.35% | 0.33 | 0.34 |
| high | 79% | 0.36% | 0.30 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | -0.075% | -16.5% | 297 |
| NVAX@2004-01-02 | NVAX | -0.071% | -15.6% | 868 |
| NBR@2004-01-02 | NBR | -0.061% | -13.4% | 2039 |
| GME@2004-01-02 | GME | 0.056% | 12.3% | 2246 |
| MRTX@2013-07-15 | MRTX | -0.051% | -11.1% | 1034 |
| RUBI@2014-04-02 | MGNI | 0.046% | 10.2% | 866 |
| CWEI@2004-01-02 |  | 0.044% | 9.7% | 1340 |
| MRNA@2018-12-07 | MRNA | 0.044% | 9.6% | 486 |
| GBT@2015-08-12 | GBT | -0.039% | -8.6% | 1261 |
| AGIO@2013-07-24 | AGIO | 0.039% | 8.5% | 1829 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00443 | 95.9% | 0.4252% | 9.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00250 | 134.8% | 0.3368% | 7.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00232 | 145.0% | -0.3364% | -7.4% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | 0.00458 | -60.6% | -0.2772% | -6.1% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00410 | 64.4% | 0.2641% | 5.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00277 | 92.7% | 0.2572% | 5.7% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00394 | 62.5% | -0.2461% | -5.4% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00310 | 78.6% | 0.2437% | 5.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00132 | 172.2% | 0.2276% | 5.0% |  |
| 2013-11-14 | TTS@2012-08-22 | TTS | 0.00518 | -39.0% | -0.2018% | -4.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: 302% of the gross P&L (11% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.10% against 0.18%).
- Against the market: long side 0.45% a year (Sharpe 0.49), short side -0.26% (Sharpe -0.27; positive = its names lagged the market); long share 233%. Raw: long 8.32%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 0.15% | 0.16 | 0.33 |
| mid | 99% | 0.18% | 0.20 | 0.34 |
| high | -83% | -0.15% | -0.17 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.039% | 21.7% | 1703 |
| HZNP@2011-07-28 | HZNP | 0.037% | 20.4% | 1954 |
| NVAX@2004-01-02 | NVAX | -0.032% | -17.8% | 861 |
| WLL@2004-01-02 | WLL | -0.029% | -16.1% | 2017 |
| ISIS@2004-01-02 | IONS | -0.029% | -16.0% | 2517 |
| RH@2012-11-02 | RH | -0.029% | -15.8% | 2016 |
| PBF@2012-12-13 | PBF | 0.028% | 15.4% | 1896 |
| SIG@2004-11-16 | SIG | 0.028% | 15.2% | 2517 |
| ELY@2004-01-02 | ELY | 0.027% | 14.8% | 2517 |
| SM@2004-01-02 | SM | 0.026% | 14.4% | 2268 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00120 | 171.6% | 0.2067% | 11.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00089 | 193.5% | 0.1729% | 9.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00112 | 130.4% | 0.1467% | 8.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00049 | 295.4% | 0.1437% | 7.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00092 | 145.0% | -0.1334% | -7.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00075 | 172.2% | 0.1295% | 7.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00120 | 101.1% | 0.1210% | 6.7% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00193 | -60.0% | 0.1159% | 6.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00068 | 168.1% | 0.1147% | 6.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00112 | 99.8% | 0.1120% | 6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.22 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **64,640**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
