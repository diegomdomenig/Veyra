# r2_sh13_long_seller_selloff_rebound__hvd_lowa_ctrl

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; Control: max(-a of d, 0) where the full-day volume of d (the shorting day) was at least 1.5 times normal (63 sessions before), 0 elsewhere; through t-1 (is it today's volume or the shorting day's?).

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.19** |
| Sharpe, gross, unsmoothed | 1.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.10 / 1.10 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.24 / 1.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 220% / 25% / 21% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.85 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0066 / 3.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.22 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.98 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 7.7% |
| cost-model cost a year | 3.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / 0.54% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.19 | 1.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.19 | 1.27 |
| residual Sharpe after momentum and reversal | 1.10 | 1.22 |
| Sharpe, gross, returns clipped at ±30% | 1.24 | 1.30 |
| rank IC x 100 | 0.12 | 0.02 |
| IC t-stat | 0.85 | 0.17 |
| P&L t-stat, gross, unsmoothed | 3.32 | 3.74 |
| Sharpe, gross, best-net half-life | 0.70 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | -0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.19 | **1.10** | 0.03 | 0.05 | 0.01 |
| unsmoothed (h0) | 1.19 | 1.10 | 0.03 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.13 | -0.25 | 0.05 | -0.01 | -0.05 | -0.11 | -0.20 | -0.01 | 0.43 | 0.03 | 0.06 | 0.15 | 0.10 | -0.02 | 0.30 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.22 | 1.19 | -11.55% | 13.94% | 110.6% |
| 2 | -2.10 | 1.00 | -3.73% | 5.26% | 41.7% |
| 5 | -1.13 | 0.74 | -1.98% | 3.03% | 24.0% |
| 10 | -0.64 | 0.65 | -1.14% | 2.05% | 16.3% |
| 20 | -0.30 | 0.62 | -0.57% | 1.46% | 11.6% |
| 40 | -0.03 | 0.67 | -0.05% | 1.11% | 8.8% |
| 60 | 0.09 | 0.70 | 0.18% | 0.97% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.13 | 0.11 | 0.07 | 0.31 | 0.30 | 0.26 | 0.21 | 0.15 | 0.17 | 0.08 | 0.19 | 0.21 | 0.23 | 0.44 | 0.50 | 0.19 | 0.30 | 0.27 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 3.05 | -4.85 | 3.05 | -4.85 | 2.56 | 1.88 |
| 2013 | 0.40 | 3.04 | -5.44 | 3.04 | -5.44 | -0.84 | -1.80 |
| 2014 | 0.72 | 2.38 | -5.50 | 2.38 | -5.50 | 0.93 | 0.14 |
| 2015 | 0.52 | 3.01 | -4.09 | 3.01 | -4.09 | 0.33 | -0.39 |
| 2016 | -0.68 | 1.21 | -5.63 | 1.21 | -5.63 | 2.14 | 1.39 |
| 2017 | -0.59 | 2.42 | -4.27 | 2.42 | -4.27 | 1.27 | 0.41 |
| 2018 | -0.26 | 0.48 | -7.37 | 0.48 | -7.37 | 0.26 | -0.54 |
| 2019 | 0.22 | 0.39 | -6.13 | 0.39 | -6.13 | 1.13 | 0.46 |
| 2020 | 0.35 | -1.37 | -5.54 | -1.37 | -5.54 | -0.38 | -0.77 |
| 2021 | 0.20 | 0.31 | -5.01 | 0.31 | -5.01 | 0.72 | 0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.19

- Top 1% of name-days: 220% of the gross P&L (25% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 1.24 (return a year 2.66% against 2.64%).
- Against the market: long side 2.60% a year (Sharpe 1.13), short side 0.05% (Sharpe 0.05; positive = its names lagged the market); long share 98%. Raw: long 10.47%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.61% | 0.43 | 0.37 |
| mid | 35% | 0.93% | 0.69 | 0.34 |
| high | 42% | 1.10% | 1.00 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.086% | 3.3% | 2285 |
| WATT@2014-03-28 | WATT | 0.075% | 2.9% | 669 |
| NCLH@2013-01-18 | NCLH | 0.075% | 2.8% | 2014 |
| BLUE@2013-06-19 | BLUE | 0.069% | 2.6% | 1868 |
| IMMU@2004-01-02 |  | 0.065% | 2.5% | 921 |
| ACAT@2004-01-02 |  | 0.063% | 2.4% | 1238 |
| MLNX@2007-02-08 |  | 0.062% | 2.3% | 2093 |
| KPTI@2013-11-06 | KPTI | -0.057% | -2.2% | 1699 |
| TREE@2008-08-21 | TREE | 0.053% | 2.0% | 1741 |
| XENT@2014-07-24 | XENT | 0.052% | 2.0% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-28 | WATT@2014-03-28 | WATT | 0.02470 | 33.2% | 0.8204% | 3.1% |  |
| 2015-12-01 | ABY@2014-06-13 | ABY | 0.05268 | 10.6% | 0.5602% | 2.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00444 | 99.8% | 0.4434% | 1.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00473 | 92.7% | 0.4381% | 1.7% |  |
| 2013-01-02 | ZIP@2011-04-14 | ZIP | 0.00802 | 47.8% | 0.3836% | 1.5% |  |
| 2021-05-19 | LBIO@2015-02-26 | IOVA | 0.00954 | -39.5% | -0.3762% | -1.4% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | 0.00886 | 41.7% | 0.3695% | 1.4% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00556 | -61.9% | -0.3446% | -1.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00304 | 112.4% | 0.3417% | 1.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00391 | 85.3% | 0.3334% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.07 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **43,934**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
