# r2_in35_no_sell_into_strength__ctrl_all

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.5 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; control: (i)-(iii) whatever the selling; score +1 while they hold, for at most 40 sessions of a run, 0 elsewhere.

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.22** |
| Sharpe, gross, unsmoothed | -0.43 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.12 / -0.32 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.23 / -0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 314% / 21% / 158% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.25 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0026 / 0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.23 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / -0.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 56% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | -0.06 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.43 | -0.63 |
| residual Sharpe after momentum and reversal | 0.12 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | -0.02 |
| rank IC x 100 | -0.06 | -0.38 |
| IC t-stat | -0.25 | -2.03 |
| P&L t-stat, gross, unsmoothed | -1.23 | -1.87 |
| Sharpe, gross, best-net half-life | 0.22 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.22 |
| best-net half-life | 40 | 40 |
| style R² | 0.44 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.22 | **0.12** | 0.30 | -0.08 | 0.40 |
| unsmoothed (h0) | -0.43 | -0.32 | 0.14 | -0.18 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.16 | 0.03 | 0.08 | -0.05 | -0.18 | 0.59 | 0.11 | 0.29 | 0.14 | -0.23 | -0.25 | -0.25 | -0.24 | 0.13 | 0.44 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.77 | -0.43 | -3.59% | 2.59% | 20.5% |
| 2 | -0.95 | -0.22 | -1.95% | 1.34% | 10.6% |
| 5 | -0.70 | -0.16 | -1.51% | 0.99% | 7.8% |
| 10 | -0.38 | 0.07 | -0.87% | 0.82% | 6.5% |
| 20 | -0.22 | 0.10 | -0.51% | 0.51% | 4.0% |
| 40 | -0.07 | 0.22 | -0.15% | 0.39% | 3.1% |
| 60 | -0.09 | 0.18 | -0.20% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.21 | -0.11 | -0.03 | -0.06 | -0.18 | -0.18 | -0.12 | -0.12 | -0.12 | -0.05 | -0.12 | -0.25 | -0.15 | -0.29 | 0.01 | -0.18 | -0.24 | -0.15 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.97 | 0.73 | 0.29 | -0.19 | -1.80 | 0.73 | 0.29 |
| 2013 | 0.19 | -0.83 | -1.19 | -1.90 | -3.80 | -0.83 | -1.19 |
| 2014 | 0.11 | -0.57 | -0.99 | 0.16 | -1.93 | -0.57 | -0.99 |
| 2015 | -0.82 | 2.31 | 2.04 | 2.32 | 0.86 | 2.31 | 2.04 |
| 2016 | 0.00 | -0.87 | -1.23 | -1.18 | -2.65 | -0.87 | -1.23 |
| 2017 | 0.20 | 0.11 | -0.20 | -1.64 | -3.18 | 0.11 | -0.20 |
| 2018 | -0.31 | 0.64 | 0.36 | 0.98 | -0.73 | 0.64 | 0.36 |
| 2019 | -1.03 | -0.92 | -1.17 | -2.82 | -4.33 | -0.92 | -1.17 |
| 2020 | 0.14 | 0.27 | 0.03 | -0.77 | -1.30 | 0.27 | 0.03 |
| 2021 | 1.15 | 0.42 | 0.20 | 0.11 | -0.83 | 0.42 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.22

- Top 1% of name-days: 314% of the gross P&L (21% of the absolute contributions); top 10 names: 158%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.51% against 0.48%).
- Against the market: long side 0.52% a year (Sharpe 0.19), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 106%. Raw: long 8.10%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 126% | 0.60% | 0.74 | 0.23 |
| mid | -13% | -0.06% | -0.06 | 0.31 |
| high | -13% | -0.06% | -0.04 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PNFP@2004-01-02 | PNFP | 0.092% | 19.2% | 2449 |
| CASH@2005-01-12 | CASH | 0.086% | 18.0% | 1203 |
| ALGN@2004-01-02 | ALGN | 0.082% | 17.2% | 2449 |
| NANO@2004-01-02 | ONTO | 0.082% | 17.1% | 1649 |
| WWE@2004-01-02 | WWE | 0.082% | 17.0% | 2449 |
| TEX@2004-01-02 | TEX | 0.079% | 16.5% | 2449 |
| HOMB@2006-06-23 | HOMB | 0.072% | 14.9% | 2449 |
| MKTX@2004-11-05 | MKTX | 0.065% | 13.6% | 2449 |
| SNAP@2017-03-02 | SNAP | 0.061% | 12.8% | 912 |
| LL@2007-11-09 | LL | 0.057% | 11.8% | 2062 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | ITRI@2004-01-02 | ITRI | 0.01812 | 18.5% | 0.3359% | 7.0% |  |
| 2020-12-14 | TTGT@2007-05-17 | TTGT | 0.02003 | -16.4% | -0.3282% | -6.8% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | 0.00518 | 55.9% | 0.2900% | 6.0% |  |
| 2021-02-26 | TPIC@2016-07-22 | TPIC | 0.01285 | -22.0% | -0.2834% | -5.9% |  |
| 2021-03-09 | ITRI@2004-01-02 | ITRI | 0.01774 | -15.6% | -0.2772% | -5.8% |  |
| 2013-09-18 | AFOP@2004-01-02 | AFOP | 0.01925 | 13.6% | 0.2615% | 5.5% |  |
| 2021-03-09 | SFIX@2017-11-17 | SFIX | 0.00925 | -28.2% | -0.2603% | -5.4% |  |
| 2021-03-03 | TTD@2016-09-21 | TTD | 0.01997 | -12.8% | -0.2553% | -5.3% |  |
| 2021-02-04 | ALGN@2004-01-02 | ALGN | 0.01983 | 12.6% | 0.2505% | 5.2% |  |
| 2021-11-18 | AEHR@2004-01-02 | AEHR | 0.01475 | -15.7% | -0.2309% | -4.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.43

- Top 1% of name-days: -127% of the gross P&L (34% of the absolute contributions); top 10 names: -39%.
- Returns clipped at ±30%: gross Sharpe -0.44 (return a year -0.88% against -0.87%).
- Against the market: long side -1.33% a year (Sharpe -0.51), short side 0.46% (Sharpe 0.37; positive = its names lagged the market); long share 154%. Raw: long 2.64%, short -3.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | -0.08% | -0.09 | 0.14 |
| mid | 33% | -0.29% | -0.28 | 0.17 |
| high | 57% | -0.50% | -0.36 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANAC@2010-11-24 |  | 0.126% | -14.5% | 422 |
| WWE@2004-01-02 | WWE | 0.090% | -10.4% | 1401 |
| CLR@2007-05-15 | CLR | 0.070% | -8.1% | 1401 |
| TDSC@2004-01-02 | DDD | 0.057% | -6.5% | 1390 |
| ASF@2004-01-02 | NSP | 0.055% | -6.4% | 1401 |
| FRED@2004-01-02 | FRED | -0.054% | 6.2% | 890 |
| PZZA@2004-01-02 | PZZA | -0.053% | 6.1% | 1401 |
| SKX@2004-01-02 | SKX | 0.050% | -5.8% | 1401 |
| TPX@2004-01-02 | TPX | -0.049% | 5.7% | 1401 |
| ROST@2004-01-02 | ROST | 0.049% | -5.6% | 1401 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-13 | ANAC@2010-11-24 | ANAC | 0.01450 | 55.9% | 0.8109% | -9.4% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | 0.01085 | -48.9% | -0.5301% | 6.1% |  |
| 2016-09-28 | TPX@2004-01-02 | TPX | 0.01898 | -22.4% | -0.4253% | 4.9% |  |
| 2020-05-05 | W@2014-10-02 | W | 0.01641 | 23.7% | 0.3888% | -4.5% |  |
| 2015-10-23 | SKX@2004-01-02 | SKX | 0.01197 | -31.5% | -0.3771% | 4.4% |  |
| 2020-03-09 | PXD@2004-01-02 | PXD | 0.00984 | -36.9% | -0.3631% | 4.2% |  |
| 2020-12-14 | TTGT@2007-05-17 | TTGT | 0.02003 | -16.4% | -0.3282% | 3.8% |  |
| 2020-06-11 | KRA@2009-12-17 | KRA | 0.02173 | -14.9% | -0.3233% | 3.7% |  |
| 2014-01-08 | FRX@2004-01-02 | FRX | 0.01686 | 17.9% | 0.3024% | -3.5% |  |
| 2015-07-30 | SKX@2004-01-02 | SKX | 0.01846 | 16.0% | 0.2953% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.07 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **74,125**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
