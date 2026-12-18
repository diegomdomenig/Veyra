# r2_al48_pat_grant_window_return__diff_rare_w4

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; grant weeks against non-grant Tuesdays over the latest 4 weeks; E_pat names with at most 26 grant weeks in the trailing 252 sessions only.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.37 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.33 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 15% / -72% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.17 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 52% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 5.1% |
| cost-model cost a year | 2.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.01% / -1.23% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.21 | 0.29 |
| residual Sharpe after momentum and reversal | 0.37 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.33 |
| rank IC x 100 | 0.01 | 0.09 |
| IC t-stat | 0.17 | 1.03 |
| P&L t-stat, gross, unsmoothed | 0.65 | 0.92 |
| Sharpe, gross, best-net half-life | 0.33 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **0.37** | -0.06 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.21 | 0.24 | -0.02 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.01 | -0.05 | -0.02 | 0.05 | 0.02 | -0.12 | 0.01 | -0.05 | -0.04 | 0.04 | 0.04 | 0.01 | 0.01 | -0.04 | 0.02 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | 0.21 | -2.40% | 2.65% | 21.0% |
| 2 | -0.79 | 0.10 | -1.91% | 1.91% | 15.2% |
| 5 | -0.67 | 0.04 | -1.62% | 1.46% | 11.6% |
| 10 | -0.52 | 0.07 | -1.25% | 1.16% | 9.2% |
| 20 | -0.42 | 0.06 | -1.00% | 0.90% | 7.2% |
| 40 | -0.15 | 0.26 | -0.36% | 0.72% | 5.7% |
| 60 | -0.04 | 0.33 | -0.09% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.01 | -0.05 | -0.16 | -0.17 | -0.18 | -0.13 | -0.13 | -0.06 | 0.02 | -0.06 | 0.03 | 0.09 | 0.13 | 0.10 | 0.15 | 0.14 | 0.13 | 0.14 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.42 | -0.06 | -0.49 | -0.41 | -1.72 | -0.06 | -0.49 |
| 2013 | 0.60 | 1.57 | 1.18 | 1.37 | -0.16 | 1.57 | 1.18 |
| 2014 | 0.06 | 0.55 | 0.18 | 0.26 | -1.14 | 0.55 | 0.18 |
| 2015 | 0.15 | -0.29 | -0.69 | 1.07 | -0.08 | -0.29 | -0.69 |
| 2016 | -0.20 | 1.45 | 1.04 | -1.02 | -2.24 | 1.45 | 1.04 |
| 2017 | -0.12 | -1.73 | -2.13 | 0.19 | -1.12 | -1.73 | -2.13 |
| 2018 | 0.04 | 0.64 | 0.30 | -0.96 | -2.17 | 0.64 | 0.30 |
| 2019 | 0.18 | 1.14 | 0.83 | 0.68 | -0.54 | 1.14 | 0.83 |
| 2020 | -0.10 | -0.19 | -0.50 | 0.52 | -0.39 | -0.19 | -0.50 |
| 2021 | -0.04 | 0.11 | -0.27 | 0.42 | -0.81 | 0.11 | -0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: 22% of the gross P&L (15% of the absolute contributions); top 10 names: -72%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.74% against 0.81%).
- Against the market: long side 2.01% a year (Sharpe 0.68), short side -1.23% (Sharpe -0.39; positive = its names lagged the market); long share 256%. Raw: long 9.89%, short -9.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.37% | 0.24 | 0.31 |
| mid | 35% | 0.28% | 0.16 | 0.36 |
| high | 20% | 0.16% | 0.12 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARRY@2004-01-02 |  | -0.207% | -25.7% | 1023 |
| AAOI@2013-09-26 | AAOI | -0.132% | -16.3% | 1553 |
| TEX@2004-01-02 | TEX | -0.121% | -15.0% | 2517 |
| MNK@2013-07-01 | MNK | -0.112% | -13.9% | 1302 |
| ITCI@2014-01-31 | ITCI | -0.109% | -13.4% | 1595 |
| PCYC@2004-01-02 |  | -0.107% | -13.3% | 857 |
| ONCE@2015-01-30 | ONCE | 0.106% | 13.1% | 209 |
| PACB@2010-10-27 | PACB | -0.104% | -12.9% | 864 |
| CPS@2013-10-17 | CPS | 0.101% | 12.5% | 1428 |
| MMSI@2004-01-02 | MMSI | 0.100% | 12.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.01093 | 86.9% | -0.9497% | -11.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00316 | 295.4% | 0.9351% | 11.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00652 | 120.1% | 0.7833% | 9.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.01012 | 76.3% | 0.7723% | 9.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00816 | 87.3% | -0.7128% | -8.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00220 | 281.1% | 0.6189% | 7.7% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00882 | 68.7% | -0.6057% | -7.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00403 | 145.0% | 0.5838% | 7.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00385 | 130.0% | 0.5002% | 6.2% |  |
| 2019-08-13 | BE@2018-07-25 | BE | 0.01062 | -42.5% | -0.4513% | -5.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: -23% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.03% against 0.50%).
- Against the market: long side 1.68% a year (Sharpe 0.58), short side -1.16% (Sharpe -0.41; positive = its names lagged the market); long share 327%. Raw: long 9.54%, short -9.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.01% | -0.00 | 0.31 |
| mid | 51% | 0.25% | 0.16 | 0.35 |
| high | 51% | 0.25% | 0.20 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | 0.143% | 28.4% | 2434 |
| AVII@2004-01-02 | SRPT | 0.141% | 28.1% | 2328 |
| AXSM@2015-11-19 | AXSM | -0.138% | -27.4% | 695 |
| SGMS@2004-01-02 | SGMS | -0.129% | -25.7% | 2436 |
| MGNX@2013-10-10 | MGNX | 0.129% | 25.6% | 1742 |
| AAOI@2013-09-26 | AAOI | -0.121% | -24.1% | 1553 |
| PBYI@2012-10-19 | PBYI | 0.119% | 23.6% | 1528 |
| AQUA@2017-11-02 | AQUA | -0.111% | -22.0% | 796 |
| FOLD@2007-05-31 | FOLD | -0.110% | -21.9% | 1783 |
| CPS@2013-10-17 | CPS | 0.101% | 20.1% | 1428 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00349 | 295.4% | 1.0297% | 20.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00342 | 230.9% | 0.7902% | 15.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00405 | 145.0% | 0.5865% | 11.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00415 | 130.0% | 0.5392% | 10.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00431 | 119.6% | 0.5158% | 10.3% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00587 | 84.2% | 0.4947% | 9.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00490 | 98.0% | 0.4804% | 9.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00271 | 170.8% | 0.4629% | 9.2% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00638 | -60.0% | -0.3830% | -7.6% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00524 | 72.0% | -0.3775% | -7.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.16 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **46,272**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
