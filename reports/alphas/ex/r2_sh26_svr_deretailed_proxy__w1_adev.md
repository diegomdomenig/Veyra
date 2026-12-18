# r2_sh26_svr_deretailed_proxy__w1_adev

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; w = 1 on a ⟂ the day's deviations of the proxies (__adev's split).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.37** |
| Sharpe, gross, unsmoothed | 1.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.34 / 1.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.57 / 1.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 11% / -6% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 2.06 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 2.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.82 |
| Sharpe, net of 5 bps/side, best-gross half-life | -11.62 |
| Sharpe, net, traded one session later | -0.82 |
| Sharpe, net of the cost model ($100M) | -2.44 |
| annual return, net of 5 bps | -1.36% |
| daily turnover | 11.7% |
| cost-model cost a year | 4.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / -0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.37 | 1.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.37 | 1.27 |
| residual Sharpe after momentum and reversal | 1.34 | 1.25 |
| Sharpe, gross, returns clipped at ±30% | 1.57 | 1.42 |
| rank IC x 100 | 0.12 | 0.12 |
| IC t-stat | 2.06 | 1.94 |
| P&L t-stat, gross, unsmoothed | 3.89 | 3.75 |
| Sharpe, gross, best-net half-life | 0.22 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.82 | -0.87 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.37 | **1.34** | -0.01 | 0.02 | 0.01 |
| unsmoothed (h0) | 1.37 | 1.34 | -0.01 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.15 | 0.01 | -0.01 | 0.02 | 0.04 | -0.07 | -0.13 | -0.06 | 0.05 | -0.03 | -0.02 | -0.03 | -0.02 | 0.03 | 0.08 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.62 | 1.37 | -11.89% | 13.04% | 103.5% |
| 2 | -4.76 | 0.82 | -5.22% | 5.88% | 46.6% |
| 5 | -2.83 | 0.56 | -3.21% | 3.58% | 28.5% |
| 10 | -1.93 | 0.43 | -2.28% | 2.53% | 20.1% |
| 20 | -1.39 | 0.31 | -1.78% | 1.92% | 15.3% |
| 40 | -1.01 | 0.24 | -1.49% | 1.59% | 12.6% |
| 60 | -0.82 | 0.22 | -1.36% | 1.47% | 11.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.09 | -0.07 | -0.07 | -0.11 | -0.01 | 0.01 | -0.11 | -0.06 | -0.03 | 0.00 | 0.01 | -0.00 | 0.02 | 0.03 | 0.04 | 0.01 | -0.07 | 0.01 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 2.86 | -11.88 | 2.86 | -11.88 | 0.28 | -0.65 |
| 2013 | 0.11 | 1.49 | -16.09 | 1.49 | -16.09 | 0.98 | -0.65 |
| 2014 | 0.54 | 3.13 | -13.14 | 3.13 | -13.14 | 0.51 | -0.47 |
| 2015 | 0.57 | 3.32 | -10.87 | 3.32 | -10.87 | -1.34 | -2.64 |
| 2016 | 0.21 | 3.12 | -9.95 | 3.12 | -9.95 | 0.99 | -0.45 |
| 2017 | 0.42 | 3.29 | -11.55 | 3.29 | -11.55 | 0.55 | -0.86 |
| 2018 | -0.27 | -0.41 | -14.20 | -0.41 | -14.20 | 0.74 | -0.37 |
| 2019 | -0.33 | -1.32 | -13.92 | -1.32 | -13.92 | -0.70 | -1.91 |
| 2020 | -0.09 | 0.88 | -8.31 | 0.88 | -8.31 | -0.14 | -0.83 |
| 2021 | -0.24 | -0.90 | -11.29 | -0.90 | -11.29 | 0.54 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.37

- Top 1% of name-days: 38% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.57 (return a year 1.53% against 1.40%).
- Against the market: long side 1.24% a year (Sharpe 1.93), short side 0.16% (Sharpe 0.24; positive = its names lagged the market); long share 89%. Raw: long 9.13%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.17% | 0.24 | 0.33 |
| mid | 45% | 0.64% | 0.91 | 0.34 |
| high | 42% | 0.59% | 1.01 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.038% | -2.7% | 1741 |
| TLRY@2018-07-19 | TLRY | -0.038% | -2.7% | 586 |
| YELL@2004-01-02 | YRCW | -0.034% | -2.5% | 1385 |
| GB@2004-01-02 | ITGR | 0.033% | 2.3% | 2501 |
| SNTA@2007-02-06 | MDGL | -0.032% | -2.3% | 1315 |
| PBYI@2012-10-19 | PBYI | 0.027% | 1.9% | 1950 |
| EHTH@2006-10-13 | EHTH | -0.026% | -1.9% | 1803 |
| MUR@2004-01-02 | MUR | 0.026% | 1.9% | 2517 |
| HP@2004-01-02 | HP | 0.026% | 1.8% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.025% | -1.8% | 1573 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00083 | 281.1% | -0.2322% | -1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00060 | 295.4% | 0.1775% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00074 | 230.9% | -0.1698% | -1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00083 | 199.7% | -0.1652% | -1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00107 | 151.2% | -0.1616% | -1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00109 | 145.0% | -0.1578% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00086 | 170.8% | -0.1471% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00076 | 193.5% | -0.1466% | -1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00102 | 140.1% | 0.1432% | 1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00077 | 168.1% | -0.1292% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.27 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **65,508**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
