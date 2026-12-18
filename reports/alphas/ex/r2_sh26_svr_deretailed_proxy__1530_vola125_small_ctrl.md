# r2_sh26_svr_deretailed_proxy__1530_vola125_small_ctrl

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; Control: __1530_vola125_ctrl in the less liquid half only (gated).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.24** |
| Sharpe, gross, unsmoothed | 2.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.21 / 2.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.43 / 2.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 21% / -0% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.11 |
| IC t-stat (Newey-West, 10 lags) | 3.57 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 70% |
| event IC (scored names only), mean / t-stat | 0.0085 / 6.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.47 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -1.52 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 8.2% |
| cost-model cost a year | 3.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.76% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.24 | 2.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.24 | 2.23 |
| residual Sharpe after momentum and reversal | 2.21 | 2.20 |
| Sharpe, gross, returns clipped at ±30% | 2.43 | 2.41 |
| rank IC x 100 | 0.30 | 0.35 |
| IC t-stat | 3.57 | 3.95 |
| P&L t-stat, gross, unsmoothed | 6.68 | 6.60 |
| Sharpe, gross, best-net half-life | 0.92 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.24 | **2.21** | 0.01 | 0.03 | 0.00 |
| unsmoothed (h0) | 2.24 | 2.21 | 0.01 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.09 | -0.09 | 0.02 | 0.00 | 0.02 | -0.07 | -0.20 | -0.01 | 0.10 | -0.01 | 0.02 | 0.04 | 0.06 | -0.02 | 0.09 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.47 | 2.24 | -11.60% | 17.16% | 136.2% |
| 2 | -1.78 | 1.53 | -3.77% | 6.76% | 53.6% |
| 5 | -0.95 | 1.12 | -1.86% | 3.81% | 30.2% |
| 10 | -0.52 | 0.97 | -0.95% | 2.49% | 19.7% |
| 20 | -0.20 | 0.91 | -0.35% | 1.69% | 13.4% |
| 40 | 0.07 | 0.93 | 0.12% | 1.22% | 9.7% |
| 60 | 0.17 | 0.92 | 0.28% | 1.04% | 8.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.07 | -0.05 | 0.05 | -0.03 | -0.11 | -0.07 | -0.02 | -0.10 | -0.06 | 0.05 | 0.02 | 0.15 | 0.10 | -0.07 | 0.11 | 0.11 | 0.06 | 0.11 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 5.13 | -3.09 | 5.13 | -3.09 | 2.76 | 1.83 |
| 2013 | 0.27 | 4.07 | -4.91 | 4.07 | -4.91 | 0.97 | -0.07 |
| 2014 | 0.26 | 2.73 | -5.45 | 2.73 | -5.45 | 4.20 | 3.27 |
| 2015 | 0.31 | 2.92 | -3.84 | 2.92 | -3.84 | 0.69 | -0.13 |
| 2016 | 0.23 | 3.67 | -3.14 | 3.67 | -3.14 | 1.31 | 0.49 |
| 2017 | 0.18 | 2.94 | -3.51 | 2.94 | -3.51 | 1.54 | 0.65 |
| 2018 | 0.19 | 0.76 | -6.45 | 0.76 | -6.45 | 0.66 | -0.16 |
| 2019 | 0.57 | 2.76 | -3.40 | 2.76 | -3.40 | 0.64 | -0.08 |
| 2020 | 0.72 | 0.59 | -4.37 | 0.59 | -4.37 | -0.19 | -0.69 |
| 2021 | -0.03 | -1.14 | -7.42 | -1.14 | -7.42 | -1.18 | -1.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.24

- Top 1% of name-days: 54% of the gross P&L (21% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 2.43 (return a year 5.95% against 5.81%).
- Against the market: long side 4.54% a year (Sharpe 1.94), short side 1.28% (Sharpe 0.54; positive = its names lagged the market); long share 78%. Raw: long 12.42%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 2.62% | 1.21 | 0.65 |
| mid | 55% | 3.20% | 1.99 | 0.35 |
| high | -0% | -0.02% | -0.18 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | -0.110% | -1.9% | 1503 |
| STRP@2013-08-01 |  | -0.101% | -1.7% | 490 |
| GSM@2009-07-30 | GSM | 0.097% | 1.7% | 1742 |
| SBLK@2007-12-03 | SBLK | 0.091% | 1.6% | 1088 |
| MGNX@2013-10-10 | MGNX | -0.085% | -1.5% | 1658 |
| UNFI@2004-01-02 | UNFI | 0.078% | 1.3% | 1524 |
| HNI@2004-01-02 | HNI | -0.078% | -1.3% | 2514 |
| SKYW@2004-01-02 | SKYW | 0.077% | 1.3% | 2517 |
| AIR@2004-01-02 | AIR | -0.075% | -1.3% | 2513 |
| PBYI@2012-10-19 | PBYI | 0.075% | 1.3% | 701 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00714 | 151.2% | -1.0798% | -1.9% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00701 | 86.9% | 0.6093% | 1.0% |  |
| 2020-11-30 | MSTR@2004-01-02 | MSTR | 0.02035 | 26.4% | 0.5365% | 0.9% |  |
| 2016-12-29 | CEMP@2012-02-03 | CEMP | -0.00865 | -57.4% | 0.4964% | 0.9% |  |
| 2015-06-15 | TRAK@2005-12-13 | TRAK | 0.00794 | 58.0% | 0.4607% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00257 | 170.8% | -0.4390% | -0.8% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00508 | 80.4% | -0.4086% | -0.7% |  |
| 2015-05-20 | AVII@2004-01-02 | SRPT | 0.00667 | 60.2% | 0.4013% | 0.7% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00667 | 59.8% | 0.3989% | 0.7% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | -0.00624 | -62.3% | 0.3884% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.38 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **66,229**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
