# r2_sh77_short_constraint_index__c8_near

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; near-threshold flag alone: -1(frun_42 >= 5) at fs >= 0.25% of shares and F >= 10,000 (SH61's variant; rank: two groups).

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 53% / 40% |
| rank IC (1 session ahead), mean | -0.0075 |
| IC information ratio, annualised | -0.92 |
| IC t-stat (Newey-West, 10 lags) | -2.98 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0075 / -2.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.75 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 3.84% |
| daily turnover | 6.0% |
| cost-model cost a year | 4.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.70% / 5.57% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.46 |
| residual Sharpe after momentum and reversal | 0.52 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.68 |
| rank IC x 100 | -0.75 | -0.00 |
| IC t-stat | -2.98 | -0.01 |
| P&L t-stat, gross, unsmoothed | 1.75 | 1.40 |
| Sharpe, gross, best-net half-life | 0.57 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.38 |
| best-net half-life | 5 | 0 |
| style R² | 0.09 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.52** | 0.06 | 0.13 | 0.00 |
| unsmoothed (h0) | 0.58 | 0.52 | 0.06 | 0.13 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | -0.16 | 0.04 | 0.05 | -0.20 | 0.00 | -0.06 | 0.05 | 0.08 | -0.05 | 0.05 | 0.10 | 0.04 | 0.03 | 0.09 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.43 | 0.58 | 3.95% | 1.10% | 8.7% |
| 2 | 0.43 | 0.56 | 3.84% | 0.88% | 7.0% |
| 5 | 0.45 | 0.57 | 3.84% | 0.76% | 6.0% |
| 10 | 0.40 | 0.51 | 3.25% | 0.67% | 5.3% |
| 20 | 0.36 | 0.47 | 2.71% | 0.60% | 4.7% |
| 40 | 0.28 | 0.39 | 1.99% | 0.55% | 4.4% |
| 60 | 0.29 | 0.40 | 2.02% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.75 | -0.78 | -0.77 | -0.79 | -0.81 | -0.75 | -0.74 | -0.74 | -0.71 | -0.72 | -0.74 | -0.77 | -0.77 | -0.78 | -0.79 | -0.79 | -0.75 | -0.73 | -0.68 | -0.62 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.09 | 2.38 | 2.18 | 2.38 | 2.18 | 2.02 | 1.88 |
| 2013 | -0.79 | -0.63 | -0.82 | -0.63 | -0.82 | -0.22 | -0.36 |
| 2014 | -1.00 | 3.45 | 3.24 | 3.45 | 3.24 | 3.57 | 3.41 |
| 2015 | -1.33 | 0.04 | -0.13 | 0.04 | -0.13 | 0.18 | 0.04 |
| 2016 | 0.24 | -1.04 | -1.19 | -1.04 | -1.19 | -0.32 | -0.45 |
| 2017 | -0.25 | -0.63 | -0.79 | -0.63 | -0.79 | -0.41 | -0.55 |
| 2018 | -0.15 | 1.30 | 1.16 | 1.30 | 1.16 | 1.38 | 1.27 |
| 2019 | -0.40 | 1.10 | 0.98 | 1.10 | 0.98 | 0.51 | 0.41 |
| 2020 | -0.92 | 0.96 | 0.83 | 0.96 | 0.83 | 0.24 | 0.13 |
| 2021 | -1.86 | 0.00 | -0.11 | 0.00 | -0.11 | 0.00 | -0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: 74% of the gross P&L (53% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 6.79% against 5.30%).
- Against the market: long side -0.42% a year (Sharpe -0.12), short side 5.74% (Sharpe 0.58; positive = its names lagged the market); long share -8%. Raw: long 7.43%, short -2.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 2.99% | 0.59 | 0.32 |
| mid | 24% | 1.27% | 0.22 | 0.36 |
| high | 19% | 1.03% | 0.18 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -1.076% | -20.3% | 2252 |
| OSTK@2004-01-02 | OSTK | 0.846% | 16.0% | 2181 |
| CRC@2014-12-01 | CRC | 0.831% | 15.7% | 943 |
| APPY@2007-08-28 | RIOT | 0.754% | 14.2% | 346 |
| BLNK@2018-02-14 | BLNK | -0.713% | -13.5% | 336 |
| CWEI@2004-01-02 |  | -0.677% | -12.8% | 1340 |
| CLVS@2011-11-16 | CLVS | 0.604% | 11.4% | 1913 |
| CONN@2004-01-02 | CONN | 0.540% | 10.2% | 1970 |
| SGY@2004-01-02 | SGY | 0.518% | 9.8% | 1027 |
| TLRY@2018-07-19 | TLRY | 0.474% | 8.9% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.06854 | 59.0% | -4.0407% | -7.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.04312 | 85.8% | -3.7003% | -7.0% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.04194 | 76.3% | -3.2015% | -6.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.02901 | 103.9% | -3.0155% | -5.7% |  |
| 2020-01-08 | CLVS@2011-11-16 | CLVS | -0.10919 | 27.2% | -2.9716% | -5.6% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.03297 | 86.9% | -2.8638% | -5.4% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | -0.04640 | 57.2% | -2.6542% | -5.0% |  |
| 2016-06-02 | CONN@2004-01-02 | CONN | -0.10050 | -26.3% | 2.6433% | 5.0% |  |
| 2019-02-27 | WATT@2014-03-28 | WATT | -0.10437 | -23.9% | 2.4940% | 4.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.01716 | 134.8% | -2.3144% | -4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.80 | -0.53 | -0.52 |

## Trials

Trials in this window, every evaluation counted: **77,100**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
