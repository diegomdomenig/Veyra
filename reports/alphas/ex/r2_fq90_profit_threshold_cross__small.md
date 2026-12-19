# r2_fq90_profit_threshold_cross__small

As the catalogue form, events outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.34** |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.60 / -0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.31 / -0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 334% / 33% / 18% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -1.35 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.10 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.61 |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | -2.34% |
| daily turnover | 3.9% |
| cost-model cost a year | 2.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.41% / -1.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.34 | -0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.34 | -0.40 |
| residual Sharpe after momentum and reversal | -0.60 | -0.56 |
| Sharpe, gross, returns clipped at ±30% | -0.31 | -0.39 |
| rank IC x 100 | -0.20 | -0.35 |
| IC t-stat | -1.35 | -2.28 |
| P&L t-stat, gross, unsmoothed | -1.10 | -1.32 |
| Sharpe, gross, best-net half-life | -0.38 | -0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 | -0.60 |
| best-net half-life | 10 | 10 |
| style R² | 0.21 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.34 | **-0.60** | 0.39 | 0.07 | 0.18 |
| unsmoothed (h0) | -0.34 | -0.60 | 0.39 | 0.07 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.07 | 0.13 | -0.05 | 0.02 | 0.09 | 0.38 | -0.07 | 0.17 | 0.06 | -0.17 | -0.24 | -0.07 | -0.16 | 0.21 | 0.21 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | -0.34 | -2.54% | 0.91% | 7.2% |
| 2 | -0.61 | -0.41 | -2.58% | 0.63% | 5.0% |
| 5 | -0.57 | -0.39 | -2.42% | 0.54% | 4.3% |
| 10 | -0.56 | -0.38 | -2.34% | 0.50% | 3.9% |
| 20 | -0.65 | -0.48 | -2.65% | 0.46% | 3.6% |
| 40 | -0.64 | -0.47 | -2.45% | 0.41% | 3.2% |
| 60 | -0.63 | -0.45 | -2.27% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.17 | -0.20 | -0.22 | -0.21 | -0.20 | -0.22 | -0.23 | -0.23 | -0.22 | -0.21 | -0.22 | -0.22 | -0.23 | -0.22 | -0.21 | -0.20 | -0.13 | -0.14 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.21 | -0.11 | -0.48 | -0.11 | -0.48 | 0.08 | -0.13 |
| 2013 | -0.32 | -0.50 | -0.87 | -0.50 | -0.87 | -0.68 | -0.94 |
| 2014 | -0.96 | -0.43 | -0.74 | -0.43 | -0.74 | -0.51 | -0.71 |
| 2015 | -0.49 | 0.58 | 0.34 | 0.58 | 0.34 | 0.36 | 0.21 |
| 2016 | 0.04 | -1.50 | -1.73 | -1.50 | -1.73 | -1.33 | -1.48 |
| 2017 | -0.65 | -0.60 | -0.89 | -0.60 | -0.89 | -0.79 | -0.98 |
| 2018 | 0.23 | -0.19 | -0.54 | -0.19 | -0.54 | -0.57 | -0.77 |
| 2019 | -0.08 | -0.62 | -0.98 | -0.62 | -0.98 | -0.24 | -0.44 |
| 2020 | -0.66 | -0.88 | -1.09 | -0.88 | -1.09 | -1.00 | -1.13 |
| 2021 | 0.93 | 1.23 | 0.93 | 1.23 | 0.93 | 1.19 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.34

- Top 1% of name-days: 334% of the gross P&L (33% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -1.25% against -1.40%).
- Against the market: long side 0.66% a year (Sharpe 0.18), short side -2.07% (Sharpe -0.42; positive = its names lagged the market); long share -47%. Raw: long 7.64%, short -9.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | -0.89% | -0.29 | 0.56 |
| mid | 40% | -0.56% | -0.21 | 0.30 |
| high | -4% | 0.05% | 0.04 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.190% | -13.5% | 445 |
| BCEI@2011-12-15 |  | 0.182% | -13.0% | 1554 |
| VIRT@2015-04-16 | VIRT | -0.172% | 12.3% | 1040 |
| CRS@2004-01-02 | CRS | -0.159% | 11.3% | 1772 |
| CUTR@2004-03-31 | CUTR | -0.158% | 11.2% | 971 |
| SM@2004-01-02 | SM | -0.151% | 10.8% | 1252 |
| OMI@2004-01-02 | OMI | 0.148% | -10.5% | 1918 |
| SGY@2004-01-02 | SGY | 0.143% | -10.2% | 823 |
| ACOR@2006-02-10 | ACOR | -0.142% | 10.1% | 1715 |
| RUBI@2014-04-02 | MGNI | -0.140% | 10.0% | 849 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.01421 | -87.3% | 1.2408% | -8.9% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00965 | 114.4% | -1.1038% | 7.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.01279 | 83.0% | -1.0611% | 7.6% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.01041 | 84.2% | -0.8766% | 6.3% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.01161 | 75.0% | -0.8705% | 6.2% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.01802 | -44.4% | 0.7994% | -5.7% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.01382 | 55.7% | -0.7693% | 5.5% |  |
| 2021-12-16 | QURE@2014-02-05 | QURE | 0.02511 | -29.6% | -0.7433% | 5.3% |  |
| 2021-12-07 | AVAV@2007-01-23 | AVAV | -0.02621 | -27.5% | 0.7201% | -5.1% |  |
| 2019-01-02 | NTGR@2004-01-02 | NTGR | -0.01948 | -35.7% | 0.6964% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.20 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **91,254**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
