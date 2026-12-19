# r2_sh77_short_constraint_index__c3_thr

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; component 3 alone: -xz(1(frun_42 >= 5)), rebuilt threshold status (doubt test; rank: two groups).

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.76 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.94 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 89% / 54% / 14% |
| rank IC (1 session ahead), mean | -0.0059 |
| IC information ratio, annualised | -0.73 |
| IC t-stat (Newey-West, 10 lags) | -2.43 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0059 / -2.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.49 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.73 |
| Sharpe, net, traded one session later | 0.72 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 9.22% |
| daily turnover | 7.8% |
| cost-model cost a year | 8.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / 10.53% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.57 |
| best-gross half-life | 2 | 20 |
| Sharpe, gross, unsmoothed | 0.81 | 0.52 |
| residual Sharpe after momentum and reversal | 0.76 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.76 |
| rank IC x 100 | -0.59 | -0.18 |
| IC t-stat | -2.43 | -1.07 |
| P&L t-stat, gross, unsmoothed | 2.49 | 1.59 |
| Sharpe, gross, best-net half-life | 0.83 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.73 | 0.52 |
| best-net half-life | 2 | 20 |
| style R² | 0.04 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.83 | **0.76** | 0.08 | 0.26 | 0.01 |
| unsmoothed (h0) | 0.81 | 0.73 | 0.07 | 0.30 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.04 | -0.07 | -0.01 | 0.04 | -0.13 | 0.01 | -0.09 | 0.06 | 0.02 | -0.03 | 0.01 | 0.05 | 0.00 | 0.02 | 0.04 | 0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.69 | 0.81 | 9.01% | 1.21% | 9.6% |
| 2 | 0.73 | 0.83 | 9.22% | 0.99% | 7.8% |
| 5 | 0.68 | 0.77 | 8.31% | 0.86% | 6.8% |
| 10 | 0.68 | 0.76 | 7.78% | 0.75% | 6.0% |
| 20 | 0.64 | 0.73 | 6.78% | 0.66% | 5.2% |
| 40 | 0.54 | 0.62 | 5.31% | 0.60% | 4.8% |
| 60 | 0.52 | 0.60 | 4.94% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.59 | -0.64 | -0.66 | -0.67 | -0.73 | -0.68 | -0.67 | -0.65 | -0.65 | -0.67 | -0.68 | -0.68 | -0.68 | -0.69 | -0.72 | -0.79 | -0.75 | -0.72 | -0.65 | -0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.18 | 2.69 | 2.57 | 2.60 | 2.45 | 2.69 | 2.57 |
| 2013 | -0.51 | 0.86 | 0.73 | 0.53 | 0.38 | 0.86 | 0.73 |
| 2014 | -1.31 | 2.02 | 1.89 | 1.36 | 1.22 | 2.02 | 1.89 |
| 2015 | -1.01 | 0.24 | 0.11 | -0.11 | -0.26 | 0.24 | 0.11 |
| 2016 | 0.25 | 1.64 | 1.53 | 1.44 | 1.31 | 1.64 | 1.53 |
| 2017 | 0.75 | 0.60 | 0.49 | 0.42 | 0.30 | 0.60 | 0.49 |
| 2018 | -0.37 | 0.64 | 0.56 | 0.64 | 0.54 | 0.64 | 0.56 |
| 2019 | -0.55 | 1.23 | 1.15 | 1.75 | 1.67 | 1.23 | 1.15 |
| 2020 | -0.32 | 0.80 | 0.71 | 1.28 | 1.18 | 0.80 | 0.71 |
| 2021 | -1.72 | -0.97 | -1.06 | -1.03 | -1.12 | -0.97 | -1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.83

- Top 1% of name-days: 89% of the gross P&L (54% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 11.28% against 10.45%).
- Against the market: long side -0.10% a year (Sharpe -0.03), short side 10.53% (Sharpe 0.81; positive = its names lagged the market); long share -1%. Raw: long 7.86%, short 2.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 2.59% | 0.38 | 0.33 |
| mid | 40% | 4.17% | 0.54 | 0.35 |
| high | 35% | 3.69% | 0.46 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | 2.086% | 20.0% | 2158 |
| GME@2004-01-02 | GME | -1.770% | -16.9% | 2233 |
| BLNK@2018-02-14 | BLNK | -1.294% | -12.4% | 319 |
| RBCN@2007-11-16 | RBCN | -1.077% | -10.3% | 691 |
| REGI@2012-01-19 | REGI | 0.993% | 9.5% | 2075 |
| SCTY@2012-12-13 |  | 0.879% | 8.4% | 750 |
| SGY@2004-01-02 | SGY | 0.836% | 8.0% | 1021 |
| BVSN@2004-01-02 | BVSN | 0.778% | 7.4% | 231 |
| HIIQ@2013-02-08 |  | 0.739% | 7.1% | 754 |
| DMN@2004-01-02 | PYX | -0.668% | -6.4% | 307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-04-08 | NBEV@2017-02-14 | NBEV | -0.16942 | 38.6% | -6.5324% | -6.3% |  |
| 2018-10-18 | MJES@2005-01-26 | PTE | -0.27477 | -17.1% | 4.6862% | 4.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.04365 | 103.9% | -4.5367% | -4.3% |  |
| 2020-03-16 | CLVS@2011-11-16 | CLVS | -0.17874 | -24.9% | 4.4506% | 4.3% |  |
| 2017-07-25 | ASPS@2009-08-10 | ASPS | -0.29250 | 14.9% | -4.3490% | -4.2% |  |
| 2020-01-08 | CLVS@2011-11-16 | CLVS | -0.15499 | 27.2% | -4.2178% | -4.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.03013 | 134.8% | -4.0620% | -3.9% |  |
| 2020-03-26 | CLVS@2011-11-16 | CLVS | -0.17659 | 21.9% | -3.8666% | -3.7% |  |
| 2016-10-21 | SGY@2004-01-02 | SGY | -0.10825 | -35.0% | 3.7872% | 3.6% |  |
| 2013-10-25 | REGI@2012-01-19 | REGI | -0.27236 | -13.6% | 3.7130% | 3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.81

- Top 1% of name-days: 93% of the gross P&L (54% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 11.36% against 10.47%).
- Against the market: long side -0.03% a year (Sharpe -0.01), short side 10.48% (Sharpe 0.79; positive = its names lagged the market); long share -0%. Raw: long 7.79%, short 2.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 3.06% | 0.44 | 0.32 |
| mid | 38% | 3.94% | 0.49 | 0.34 |
| high | 33% | 3.46% | 0.41 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | 1.953% | 18.7% | 2150 |
| GME@2004-01-02 | GME | -1.582% | -15.1% | 2221 |
| BLNK@2018-02-14 | BLNK | -1.250% | -11.9% | 315 |
| RBCN@2007-11-16 | RBCN | -1.230% | -11.8% | 691 |
| CLVS@2011-11-16 | CLVS | 1.207% | 11.5% | 1882 |
| REGI@2012-01-19 | REGI | 1.039% | 9.9% | 2067 |
| MJES@2005-01-26 | PTE | 0.937% | 9.0% | 272 |
| SCTY@2012-12-13 |  | 0.878% | 8.4% | 746 |
| SGY@2004-01-02 | SGY | 0.811% | 7.8% | 1017 |
| HIIQ@2013-02-08 |  | 0.798% | 7.6% | 754 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-04-08 | NBEV@2017-02-14 | NBEV | -0.16955 | 38.6% | -6.5373% | -6.3% |  |
| 2020-03-16 | CLVS@2011-11-16 | CLVS | -0.24775 | -24.9% | 6.1691% | 5.9% |  |
| 2019-12-11 | GME@2004-01-02 | GME | -0.34998 | -15.1% | 5.2686% | 5.0% |  |
| 2017-03-28 | KMRT@2004-01-02 | SHLD | -0.23696 | 19.8% | -4.6990% | -4.5% |  |
| 2020-03-12 | CLVS@2011-11-16 | CLVS | -0.23541 | -19.9% | 4.6930% | 4.5% |  |
| 2018-10-18 | MJES@2005-01-26 | PTE | -0.27511 | -17.1% | 4.6920% | 4.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.04504 | 103.9% | -4.6808% | -4.5% |  |
| 2017-07-25 | ASPS@2009-08-10 | ASPS | -0.29603 | 14.9% | -4.4016% | -4.2% |  |
| 2020-01-08 | CLVS@2011-11-16 | CLVS | -0.15849 | 27.2% | -4.3132% | -4.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.02988 | 134.8% | -4.0289% | -3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.69 | -0.43 | -0.39 |

## Trials

Trials in this window, every evaluation counted: **75,756**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
