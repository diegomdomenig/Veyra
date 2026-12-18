# r2_sh26_svr_deretailed_proxy__a5_ctrl

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; Control: -M_5(a), SH9's abnormal short ratio a = Z_63(q*) (the doubt control at w = 5).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.58 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 11% / -5% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.25 |
| IC t-stat (Newey-West, 10 lags) | -0.72 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.96 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -1.33 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 7.7% |
| cost-model cost a year | 2.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.60 |
| residual Sharpe after momentum and reversal | 0.58 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.76 |
| rank IC x 100 | -0.04 | -0.03 |
| IC t-stat | -0.72 | -0.54 |
| P&L t-stat, gross, unsmoothed | 2.04 | 1.84 |
| Sharpe, gross, best-net half-life | 0.51 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **0.58** | 0.01 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.68 | 0.58 | 0.01 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.21 | -0.06 | 0.01 | 0.00 | 0.00 | 0.02 | -0.14 | -0.07 | 0.19 | -0.03 | -0.04 | -0.02 | -0.01 | 0.02 | 0.11 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.96 | 0.68 | -4.23% | 4.71% | 37.4% |
| 2 | -2.38 | 0.37 | -2.60% | 2.76% | 21.9% |
| 5 | -1.60 | 0.35 | -1.81% | 1.96% | 15.5% |
| 10 | -1.09 | 0.40 | -1.28% | 1.51% | 12.0% |
| 20 | -0.74 | 0.43 | -0.93% | 1.21% | 9.6% |
| 40 | -0.45 | 0.48 | -0.62% | 1.04% | 8.2% |
| 60 | -0.29 | 0.51 | -0.44% | 0.97% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.07 | -0.09 | -0.10 | -0.09 | -0.07 | -0.06 | -0.05 | -0.03 | 0.00 | 0.02 | 0.02 | 0.03 | 0.01 | 0.01 | -0.00 | -0.01 | -0.01 | 0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | 1.01 | -4.77 | 1.01 | -4.77 | 0.75 | -0.20 |
| 2013 | 0.21 | 1.35 | -5.07 | 1.35 | -5.07 | 1.00 | -0.10 |
| 2014 | 0.41 | 2.38 | -2.49 | 2.38 | -2.49 | 0.98 | 0.28 |
| 2015 | 0.23 | 1.11 | -4.09 | 1.11 | -4.09 | -0.82 | -1.77 |
| 2016 | -0.06 | 1.61 | -3.25 | 1.61 | -3.25 | 0.93 | -0.06 |
| 2017 | 0.25 | 2.36 | -3.53 | 2.36 | -3.53 | 0.12 | -0.84 |
| 2018 | -0.37 | -0.11 | -4.77 | -0.11 | -4.77 | 1.03 | 0.13 |
| 2019 | -0.31 | -0.94 | -5.66 | -0.94 | -5.66 | 0.07 | -0.76 |
| 2020 | -0.25 | -0.26 | -3.28 | -0.26 | -3.28 | -0.05 | -0.60 |
| 2021 | -0.31 | -0.37 | -4.21 | -0.37 | -4.21 | 1.24 | 0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: 36% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 0.88% against 0.73%).
- Against the market: long side 0.70% a year (Sharpe 1.18), short side 0.03% (Sharpe 0.05; positive = its names lagged the market); long share 96%. Raw: long 8.58%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.06% | -0.09 | 0.33 |
| mid | 43% | 0.31% | 0.45 | 0.34 |
| high | 65% | 0.47% | 0.84 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.038% | 5.2% | 2285 |
| HP@2004-01-02 | HP | 0.034% | 4.7% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.031% | -4.3% | 1742 |
| TCK@2006-06-29 | TECK | 0.031% | 4.2% | 2434 |
| ZGNX@2010-11-23 | ZGNX | -0.029% | -4.0% | 1574 |
| AGIO@2013-07-24 | AGIO | 0.029% | 4.0% | 1868 |
| LXU@2004-01-02 | LXU | -0.029% | -4.0% | 1592 |
| CTMX@2015-10-08 | CTMX | -0.027% | -3.7% | 946 |
| SNTA@2007-02-06 | MDGL | -0.027% | -3.7% | 1319 |
| TLRY@2018-07-19 | TLRY | -0.026% | -3.5% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00098 | 281.1% | -0.2763% | -3.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00097 | 230.9% | -0.2236% | -3.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00107 | 151.2% | -0.1612% | -2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00082 | 193.5% | -0.1590% | -2.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00100 | 146.0% | -0.1461% | -2.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00106 | 130.4% | -0.1384% | -1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00092 | 145.0% | -0.1328% | -1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00065 | 199.7% | -0.1305% | -1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00096 | 134.8% | 0.1290% | 1.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00096 | 119.6% | -0.1154% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | 0.05 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **63,961**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
