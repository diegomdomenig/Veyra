# r2_ps45_rule201_trigger_daily__1530_exp_dn

__1530_exp, only names at or below the close of t-1 at 15:30 of t (still falling).

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.62** |
| Sharpe, gross, unsmoothed | 1.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.69 / 1.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.64 / 1.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 102% / 55% / 10% |
| rank IC (1 session ahead), mean | -0.0070 |
| IC information ratio, annualised | -0.82 |
| IC t-stat (Newey-West, 10 lags) | -1.90 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0184 / -1.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.17 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | -1.48 |
| Sharpe, net of the cost model ($100M) | -13.56 |
| annual return, net of 5 bps | 0.64% |
| daily turnover | 89.6% |
| cost-model cost a year | 150.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.09% / 13.17% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 53% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.62 | 1.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.62 | 1.52 |
| residual Sharpe after momentum and reversal | 1.69 | 1.65 |
| Sharpe, gross, returns clipped at ±30% | 1.64 | 1.53 |
| rank IC x 100 | -0.70 | -0.06 |
| IC t-stat | -1.90 | -0.23 |
| P&L t-stat, gross, unsmoothed | 5.17 | 4.98 |
| Sharpe, gross, best-net half-life | 1.62 | 1.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.44 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.62 | **1.69** | -0.01 | -0.17 | 0.01 |
| unsmoothed (h0) | 1.62 | 1.69 | -0.01 | -0.17 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.04 | -0.05 | -0.03 | 0.05 | -0.03 | -0.01 | 0.13 | -0.01 | -0.01 | -0.01 | -0.02 | 0.03 | -0.03 | -0.00 | 0.03 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 1.62 | 0.64% | 11.29% | 89.6% |
| 2 | 0.02 | 0.73 | 0.13% | 3.86% | 30.6% |
| 5 | -0.14 | 0.37 | -0.58% | 1.85% | 14.7% |
| 10 | -0.07 | 0.32 | -0.26% | 1.18% | 9.3% |
| 20 | -0.11 | 0.21 | -0.39% | 0.88% | 7.0% |
| 40 | -0.08 | 0.21 | -0.27% | 0.75% | 6.0% |
| 60 | -0.07 | 0.20 | -0.25% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.70 | -0.39 | -0.67 | -1.00 | -0.41 | -0.65 | -0.39 | -0.60 | -0.56 | -0.76 | -0.66 | -0.57 | -0.10 | -0.65 | -1.07 | -0.67 | -0.75 | -0.48 | -0.58 | -0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.74 | 2.17 | 0.15 | 2.17 | 0.15 | 2.17 | 0.15 |
| 2013 | -0.01 | 1.60 | 0.12 | 1.60 | 0.12 | 1.60 | 0.12 |
| 2014 | -0.31 | 1.65 | 0.06 | 1.65 | 0.06 | 1.65 | 0.06 |
| 2015 | -1.97 | 2.83 | 1.73 | 2.83 | 1.73 | 2.83 | 1.73 |
| 2016 | 1.41 | 2.75 | 1.02 | 2.75 | 1.02 | 2.75 | 1.02 |
| 2017 | -0.57 | 2.01 | 0.26 | 2.01 | 0.26 | 2.01 | 0.26 |
| 2018 | -0.18 | 1.39 | -0.32 | 1.39 | -0.32 | 1.39 | -0.32 |
| 2019 | -0.21 | 3.15 | 1.49 | 3.15 | 1.49 | 3.15 | 1.49 |
| 2020 | -1.14 | 0.22 | -1.37 | 0.22 | -1.37 | 0.22 | -1.37 |
| 2021 | -3.19 | -0.83 | -2.18 | -0.83 | -2.18 | -0.83 | -2.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.62

- Top 1% of name-days: 102% of the gross P&L (55% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.64 (return a year 11.45% against 12.06%).
- Against the market: long side -1.09% a year (Sharpe -0.36), short side 13.17% (Sharpe 1.58; positive = its names lagged the market); long share -9%. Raw: long 1.42%, short 10.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 7.15% | 1.53 | 0.19 |
| mid | 31% | 3.73% | 0.75 | 0.19 |
| high | 10% | 1.18% | 0.30 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZFGN@2014-06-19 | ZFGN | 0.727% | 6.0% | 173 |
| ARIA@2004-01-02 | ARIA | 0.432% | 3.6% | 642 |
| XNCR@2013-12-03 | XNCR | -0.335% | -2.8% | 719 |
| WKHS@2016-01-07 | WKHS | 0.312% | 2.6% | 216 |
| CBAY@2014-06-20 | CBAY | 0.311% | 2.6% | 242 |
| APPY@2007-08-28 | RIOT | 0.288% | 2.4% | 257 |
| CY@2004-01-02 |  | -0.276% | -2.3% | 1110 |
| ECOM@2013-05-23 | ECOM | -0.258% | -2.1% | 349 |
| CLVS@2011-11-16 | CLVS | 0.252% | 2.1% | 1072 |
| MDV@2006-03-15 |  | -0.242% | -2.0% | 607 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.12168 | -60.6% | 7.3711% | 6.1% |  |
| 2020-03-17 | XNCR@2013-12-03 | XNCR | -0.08906 | 37.7% | -3.3619% | -2.8% |  |
| 2019-06-11 | CBAY@2014-06-20 | CBAY | -0.06424 | -45.4% | 2.9194% | 2.4% |  |
| 2020-03-10 | CY@2004-01-02 | CY | -0.05788 | 48.9% | -2.8298% | -2.3% |  |
| 2018-05-08 | GOGO@2013-06-21 | GOGO | -0.07167 | -35.7% | 2.5562% | 2.1% |  |
| 2016-03-31 | MDV@2006-03-15 | MDVN | -0.11062 | 23.0% | -2.5415% | -2.1% |  |
| 2014-11-07 | ECOM@2013-05-23 | ECOM | -0.05253 | 46.3% | -2.4326% | -2.0% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.03820 | -57.4% | 2.1929% | 1.8% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | -0.06668 | -32.3% | 2.1568% | 1.8% |  |
| 2019-02-22 | TTD@2016-09-21 | TTD | -0.06701 | 31.4% | -2.1034% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.71 | -0.71 | -0.52 |

## Trials

Trials in this window, every evaluation counted: **47,868**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
