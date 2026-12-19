# r2_sh77_short_constraint_index__c2_small_z

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; component 2 alone (-xz(ln(fm_126 + 0.001%))), the less liquid half only (gated), z transform.

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.92 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.96 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -41% / 14% / -15% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.37 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 2.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.66 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.59 |
| Sharpe, net, traded one session later | 0.62 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 1.87% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.07% / 1.48% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.90 | 0.57 |
| residual Sharpe after momentum and reversal | 0.92 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.67 |
| rank IC x 100 | 0.13 | 0.35 |
| IC t-stat | 1.37 | 3.18 |
| P&L t-stat, gross, unsmoothed | 2.66 | 1.67 |
| Sharpe, gross, best-net half-life | 0.86 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 | 0.42 |
| best-net half-life | 5 | 20 |
| style R² | 0.51 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.90 | **0.92** | -0.08 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.90 | 0.92 | -0.08 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | -0.00 | -0.42 | -0.04 | 0.17 | -0.56 | -0.12 | -0.03 | -0.07 | 0.18 | 0.14 | 0.21 | 0.33 | 0.18 | -0.24 | 0.51 | 0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.59 | 0.90 | 1.78% | 0.67% | 5.3% |
| 2 | 0.62 | 0.87 | 1.86% | 0.50% | 4.0% |
| 5 | 0.63 | 0.86 | 1.87% | 0.44% | 3.5% |
| 10 | 0.62 | 0.85 | 1.84% | 0.40% | 3.2% |
| 20 | 0.60 | 0.82 | 1.76% | 0.38% | 3.0% |
| 40 | 0.56 | 0.78 | 1.63% | 0.36% | 2.9% |
| 60 | 0.54 | 0.75 | 1.56% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.12 | 0.12 | 0.11 | 0.11 | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 | 0.13 | 0.12 | 0.11 | 0.13 | 0.12 | 0.11 | 0.12 | 0.12 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 3.06 | 2.66 | 3.06 | 2.66 | 3.00 | 2.71 |
| 2013 | 0.39 | 0.36 | -0.03 | 0.36 | -0.03 | 0.24 | -0.05 |
| 2014 | -0.06 | 1.79 | 1.39 | 1.79 | 1.39 | 1.79 | 1.49 |
| 2015 | 0.04 | 0.73 | 0.41 | 0.73 | 0.41 | 0.96 | 0.71 |
| 2016 | 0.88 | 3.39 | 3.08 | 3.39 | 3.08 | 3.30 | 3.05 |
| 2017 | -0.14 | 0.48 | 0.14 | 0.48 | 0.14 | 0.24 | -0.01 |
| 2018 | 0.01 | 0.57 | 0.21 | 0.57 | 0.21 | 0.50 | 0.22 |
| 2019 | -0.04 | 0.74 | 0.37 | 0.74 | 0.37 | 0.70 | 0.42 |
| 2020 | -0.60 | -1.47 | -1.70 | -1.47 | -1.70 | -1.52 | -1.71 |
| 2021 | 0.29 | 1.26 | 1.04 | 1.26 | 1.04 | 1.29 | 1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.90

- Top 1% of name-days: -41% of the gross P&L (14% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 2.79% against 2.70%).
- Against the market: long side 1.19% a year (Sharpe 0.49), short side 1.49% (Sharpe 0.56; positive = its names lagged the market); long share 45%. Raw: long 9.07%, short -6.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 140% | 3.77% | 1.04 | 0.66 |
| mid | -40% | -1.09% | -0.39 | 0.34 |
| high | 1% | 0.02% | 0.43 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.099% | 3.7% | 1658 |
| STRP@2013-08-01 |  | -0.093% | -3.5% | 495 |
| ALLK@2018-07-19 | ALLK | -0.088% | -3.2% | 485 |
| PRTA@2012-12-21 | PRTA | 0.085% | 3.2% | 1907 |
| USNA@2004-01-02 | USNA | -0.078% | -2.9% | 2501 |
| SPWRA@2008-09-30 | SPWR | -0.070% | -2.6% | 819 |
| PTC@2004-01-02 | PAR | -0.070% | -2.6% | 441 |
| VPRT@2005-09-30 | CMPR | -0.068% | -2.5% | 2165 |
| CCXI@2012-02-08 | CCXI | -0.062% | -2.3% | 283 |
| AIMT@2015-08-06 | AIMT | -0.061% | -2.3% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00380 | 171.6% | -0.6514% | -2.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00234 | 230.9% | 0.5409% | 2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00296 | 168.1% | -0.4971% | -1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00311 | 146.0% | 0.4539% | 1.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00399 | 110.5% | -0.4410% | -1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00275 | 151.2% | -0.4160% | -1.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00144 | 281.1% | 0.4047% | 1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00270 | 130.4% | 0.3520% | 1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00257 | 130.0% | -0.3341% | -1.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00240 | 124.5% | -0.2984% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.23 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **77,226**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
