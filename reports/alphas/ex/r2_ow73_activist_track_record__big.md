# r2_ow73_activist_track_record__big

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; more liquid half at K-1.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.33** |
| Sharpe, gross, unsmoothed | -0.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.45 / -0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.33 / -0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 60% / 207% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.65 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0244 / -2.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.08 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -3.45% |
| daily turnover | 6.4% |
| cost-model cost a year | 3.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -3.70% / 1.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.33 | -0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.33 | -0.30 |
| residual Sharpe after momentum and reversal | -0.45 | -0.42 |
| Sharpe, gross, returns clipped at ±30% | -0.33 | -0.31 |
| rank IC x 100 | -0.13 | -0.15 |
| IC t-stat | -0.65 | -0.92 |
| P&L t-stat, gross, unsmoothed | -1.08 | -0.98 |
| Sharpe, gross, best-net half-life | -0.33 | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.39 |
| best-net half-life | 0 | 0 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.33 | **-0.45** | 0.13 | 0.22 | 0.02 |
| unsmoothed (h0) | -0.33 | -0.45 | 0.13 | 0.22 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.05 | -0.03 | -0.00 | 0.09 | 0.06 | -0.12 | 0.04 | 0.01 | -0.10 | 0.01 | -0.03 | -0.05 | 0.05 | 0.04 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | -0.33 | -3.45% | 0.81% | 6.4% |
| 2 | -0.55 | -0.42 | -3.93% | 0.66% | 5.3% |
| 5 | -0.54 | -0.42 | -3.84% | 0.59% | 4.7% |
| 10 | -0.53 | -0.42 | -3.66% | 0.54% | 4.3% |
| 20 | -0.60 | -0.49 | -3.93% | 0.50% | 3.9% |
| 40 | -0.68 | -0.56 | -3.98% | 0.45% | 3.6% |
| 60 | -0.70 | -0.57 | -3.73% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.08 | -0.08 | -0.13 | -0.24 | -0.24 | -0.19 | -0.18 | -0.17 | -0.11 | -0.09 | -0.06 | -0.10 | -0.11 | -0.11 | -0.15 | -0.19 | -0.17 | -0.23 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 0.68 | 0.51 | 0.68 | 0.51 | 0.68 | 0.51 |
| 2013 | 0.11 | -2.13 | -2.30 | -2.13 | -2.30 | -2.13 | -2.30 |
| 2014 | 0.55 | 0.69 | 0.48 | 0.69 | 0.48 | 0.69 | 0.48 |
| 2015 | -0.91 | -1.13 | -1.37 | -1.13 | -1.37 | -1.13 | -1.37 |
| 2016 | 0.42 | -1.75 | -1.89 | -1.75 | -1.89 | -1.75 | -1.89 |
| 2017 | 0.04 | -0.66 | -0.84 | -0.66 | -0.84 | -0.66 | -0.84 |
| 2018 | 0.25 | 0.77 | 0.57 | 0.77 | 0.57 | 0.77 | 0.57 |
| 2019 | 1.05 | -1.10 | -1.22 | -1.10 | -1.22 | -1.10 | -1.22 |
| 2020 | -1.87 | 1.73 | 1.62 | 1.73 | 1.62 | 1.73 | 1.62 |
| 2021 | -0.82 | -1.63 | -1.76 | -1.63 | -1.76 | -1.63 | -1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.33

- Top 1% of name-days: 79% of the gross P&L (60% of the absolute contributions); top 10 names: 207%.
- Returns clipped at ±30%: gross Sharpe -0.33 (return a year -2.32% against -2.39%).
- Against the market: long side -3.70% a year (Sharpe -0.63), short side 1.27% (Sharpe 0.19; positive = its names lagged the market); long share 152%. Raw: long 3.76%, short -6.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | -0.32% | -0.13 | 0.18 |
| mid | 66% | -1.58% | -0.28 | 0.36 |
| high | 21% | -0.50% | -0.10 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EHTH@2006-10-13 | EHTH | -1.267% | 53.0% | 1808 |
| NFLX@2004-01-02 | NFLX | -0.940% | 39.3% | 2501 |
| CLDR@2017-04-28 |  | -0.828% | 34.6% | 867 |
| LKQX@2004-01-02 | LKQ | -0.785% | 32.8% | 2501 |
| LNG@2004-01-02 | LNG | -0.569% | 23.8% | 2501 |
| CRZO@2004-01-02 |  | -0.512% | 21.4% | 2013 |
| CSTR@2004-01-02 |  | -0.510% | 21.3% | 1196 |
| AOL@2009-12-10 |  | 0.438% | -18.3% | 879 |
| WBMD@2005-09-29 |  | 0.426% | -17.8% | 1447 |
| HLF@2004-12-16 | HLF | -0.415% | 17.3% | 2501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-05 | OXY@2004-01-02 | OXY | -0.13594 | 33.7% | -4.5808% | 19.2% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | -0.09470 | 42.2% | -3.9987% | 16.7% |  |
| 2020-03-12 | LKQX@2004-01-02 | LKQ | 0.34762 | -11.1% | -3.8703% | 16.2% |  |
| 2020-03-16 | OXY@2004-01-02 | OXY | -0.24503 | -15.7% | 3.8490% | -16.1% |  |
| 2020-03-13 | OXY@2004-01-02 | OXY | -0.16826 | 19.9% | -3.3538% | 14.0% |  |
| 2018-12-24 | DVMT@2016-09-07 | DVMT | -0.15374 | -21.6% | 3.3269% | -13.9% |  |
| 2019-09-16 | CRZO@2004-01-02 | CRZO | 0.15412 | 19.5% | 3.0103% | -12.6% |  |
| 2012-10-25 | GDI@2004-01-02 | GDI | -0.14567 | 20.5% | -2.9931% | 12.5% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | 0.08539 | -34.7% | -2.9612% | 12.4% |  |
| 2020-04-17 | DK@2006-05-04 | DK | -0.12553 | 23.5% | -2.9559% | 12.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.44 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **65,907**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
