# r2_sh26_svr_deretailed_proxy__a10_vwx_ctrl

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; Control: SH9's a (Z_63 of q*) with __vwx's construction: the earnings-reaction days blanked in the series and its history, days weighted by TV over 10 sessions (the SH9-equivalent of __vwx).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.21** |
| Sharpe, gross, unsmoothed | 1.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.09 / 1.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.42 / 1.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 12% / 0% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 1.99 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.11 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 5.9% |
| cost-model cost a year | 1.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / 0.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.21 | 1.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.21 | 1.16 |
| residual Sharpe after momentum and reversal | 1.09 | 1.07 |
| Sharpe, gross, returns clipped at ±30% | 1.42 | 1.33 |
| rank IC x 100 | 0.12 | 0.13 |
| IC t-stat | 1.99 | 2.15 |
| P&L t-stat, gross, unsmoothed | 3.58 | 3.53 |
| Sharpe, gross, best-net half-life | 0.78 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.21 | **1.09** | 0.01 | 0.05 | 0.03 |
| unsmoothed (h0) | 1.21 | 1.09 | 0.01 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.14 | -0.16 | -0.03 | 0.06 | -0.22 | -0.01 | -0.20 | -0.01 | 0.18 | -0.03 | 0.02 | 0.06 | 0.00 | -0.04 | 0.16 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.11 | 1.21 | -2.41% | 3.55% | 28.2% |
| 2 | -1.28 | 1.02 | -1.40% | 2.27% | 18.0% |
| 5 | -0.65 | 0.85 | -0.73% | 1.43% | 11.4% |
| 10 | -0.35 | 0.85 | -0.42% | 1.16% | 9.2% |
| 20 | -0.17 | 0.79 | -0.22% | 0.96% | 7.6% |
| 40 | 0.02 | 0.79 | 0.03% | 0.81% | 6.4% |
| 60 | 0.12 | 0.78 | 0.17% | 0.74% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.09 | 0.05 | 0.07 | 0.07 | 0.09 | 0.10 | 0.07 | 0.06 | 0.07 | 0.08 | 0.06 | 0.05 | 0.06 | 0.09 | 0.10 | 0.09 | 0.10 | 0.09 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 2.81 | -0.99 | 2.81 | -0.99 | 2.19 | 1.39 |
| 2013 | 0.41 | 1.93 | -2.58 | 1.93 | -2.58 | 0.75 | -0.13 |
| 2014 | 0.56 | 3.35 | -0.34 | 3.35 | -0.34 | 0.97 | 0.36 |
| 2015 | 0.39 | 2.29 | -1.61 | 2.29 | -1.61 | -0.23 | -0.96 |
| 2016 | -0.06 | 1.31 | -2.33 | 1.31 | -2.33 | 1.16 | 0.36 |
| 2017 | 0.15 | 2.26 | -1.69 | 2.26 | -1.69 | 0.87 | 0.07 |
| 2018 | -0.19 | 0.63 | -2.95 | 0.63 | -2.95 | 0.80 | 0.02 |
| 2019 | -0.22 | -1.02 | -4.34 | -1.02 | -4.34 | 1.56 | 0.86 |
| 2020 | -0.06 | 0.32 | -1.82 | 0.32 | -1.82 | -0.58 | -1.05 |
| 2021 | -0.03 | -0.01 | -2.83 | -0.01 | -2.83 | 1.32 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.21

- Top 1% of name-days: 16% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.42 (return a year 1.58% against 1.39%).
- Against the market: long side 0.77% a year (Sharpe 1.04), short side 0.62% (Sharpe 0.83; positive = its names lagged the market); long share 56%. Raw: long 8.65%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.50% | 0.65 | 0.34 |
| mid | 31% | 0.44% | 0.60 | 0.34 |
| high | 33% | 0.46% | 0.75 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.044% | -3.2% | 1374 |
| FOSL@2004-01-02 | FOSL | 0.036% | 2.6% | 1853 |
| HP@2004-01-02 | HP | 0.035% | 2.5% | 2197 |
| GME@2004-01-02 | GME | 0.034% | 2.5% | 2021 |
| IIVI@2004-01-02 | IIVI | 0.033% | 2.4% | 2197 |
| LXU@2004-01-02 | LXU | -0.033% | -2.4% | 1400 |
| MGNX@2013-10-10 | MGNX | -0.032% | -2.3% | 1518 |
| COTY@2013-06-13 | COTY | -0.028% | -2.0% | 1567 |
| CTMX@2015-10-08 | CTMX | -0.027% | -1.9% | 826 |
| TCK@2006-06-29 | TECK | 0.027% | 1.9% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00130 | 230.9% | -0.3010% | -2.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00081 | 281.1% | -0.2268% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00104 | 193.5% | -0.2015% | -1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00131 | 146.0% | -0.1919% | -1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00157 | 114.4% | 0.1797% | 1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00159 | 112.2% | -0.1788% | -1.3% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00186 | 68.7% | -0.1278% | -0.9% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00228 | -54.0% | -0.1231% | -0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00100 | 119.6% | -0.1193% | -0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00059 | 199.7% | -0.1186% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.13 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **66,397**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
