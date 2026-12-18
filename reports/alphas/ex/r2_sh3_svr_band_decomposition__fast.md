# r2_sh3_svr_band_decomposition__fast

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; the fast band -(E2 - E10).

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.03** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.94 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.18 / 1.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 11% / -7% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.21 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.99 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.35 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -2.17 |
| annual return, net of 5 bps | -0.99% |
| daily turnover | 11.4% |
| cost-model cost a year | 4.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / -0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.03 | 0.96 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.03 | 0.96 |
| residual Sharpe after momentum and reversal | 0.94 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 1.18 | 1.08 |
| rank IC x 100 | 0.01 | 0.03 |
| IC t-stat | 0.21 | 0.48 |
| P&L t-stat, gross, unsmoothed | 2.99 | 2.84 |
| Sharpe, gross, best-net half-life | 0.42 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 | -0.51 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.03 | **0.94** | 0.01 | 0.03 | 0.01 |
| unsmoothed (h0) | 1.03 | 0.94 | 0.01 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.18 | -0.05 | 0.03 | -0.00 | 0.02 | 0.01 | -0.15 | -0.04 | 0.16 | -0.03 | -0.03 | 0.01 | 0.01 | 0.04 | 0.10 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.35 | 1.03 | -5.53% | 6.34% | 50.3% |
| 2 | -2.99 | 0.40 | -3.21% | 3.39% | 26.9% |
| 5 | -2.24 | 0.27 | -2.46% | 2.51% | 20.0% |
| 10 | -1.69 | 0.32 | -1.94% | 2.05% | 16.3% |
| 20 | -1.22 | 0.36 | -1.53% | 1.73% | 13.7% |
| 40 | -0.80 | 0.42 | -1.16% | 1.52% | 12.0% |
| 60 | -0.60 | 0.42 | -0.99% | 1.43% | 11.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.05 | -0.13 | -0.14 | -0.11 | -0.07 | -0.08 | -0.11 | -0.07 | -0.04 | -0.01 | -0.03 | -0.01 | -0.01 | -0.01 | -0.04 | -0.05 | -0.05 | -0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 1.69 | -5.93 | 1.69 | -5.93 | 0.92 | -0.17 |
| 2013 | 0.09 | 1.34 | -6.99 | 1.34 | -6.99 | 1.22 | -0.25 |
| 2014 | 0.32 | 2.26 | -4.42 | 2.26 | -4.42 | 0.70 | -0.14 |
| 2015 | 0.46 | 2.37 | -4.74 | 2.37 | -4.74 | -0.41 | -1.68 |
| 2016 | -0.06 | 1.86 | -4.72 | 1.86 | -4.72 | -0.10 | -1.50 |
| 2017 | 0.33 | 2.95 | -5.30 | 2.95 | -5.30 | 0.35 | -0.98 |
| 2018 | -0.32 | -0.21 | -6.90 | -0.21 | -6.90 | 0.25 | -0.93 |
| 2019 | -0.25 | -0.58 | -6.99 | -0.58 | -6.99 | 0.19 | -0.79 |
| 2020 | -0.17 | 0.19 | -4.02 | 0.19 | -4.02 | 0.03 | -0.70 |
| 2021 | -0.27 | -0.13 | -5.57 | -0.13 | -5.57 | 0.99 | 0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.03

- Top 1% of name-days: 65% of the gross P&L (11% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 1.16% against 1.06%).
- Against the market: long side 0.85% a year (Sharpe 1.38), short side 0.20% (Sharpe 0.32; positive = its names lagged the market); long share 81%. Raw: long 8.72%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.01 | 0.36 |
| mid | 44% | 0.47% | 0.68 | 0.34 |
| high | 55% | 0.59% | 1.16 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.039% | -3.7% | 1742 |
| HP@2004-01-02 | HP | 0.031% | 2.9% | 2517 |
| KPTI@2013-11-06 | KPTI | -0.031% | -2.9% | 1699 |
| SNTA@2007-02-06 | MDGL | -0.030% | -2.8% | 1319 |
| LXU@2004-01-02 | LXU | -0.029% | -2.7% | 1592 |
| TCK@2006-06-29 | TECK | 0.028% | 2.6% | 2434 |
| GME@2004-01-02 | GME | 0.026% | 2.5% | 2285 |
| YELL@2004-01-02 | YRCW | -0.025% | -2.4% | 1386 |
| TLRY@2018-07-19 | TLRY | -0.025% | -2.4% | 588 |
| MEOH@2004-01-02 | MEOH | 0.025% | 2.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00094 | 230.9% | -0.2159% | -2.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00072 | 281.1% | -0.2022% | -1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00113 | 151.2% | -0.1712% | -1.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00103 | 140.1% | 0.1443% | 1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00099 | 145.0% | -0.1431% | -1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00102 | 130.4% | -0.1325% | -1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00061 | 199.7% | -0.1219% | -1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00098 | 119.6% | -0.1177% | -1.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00099 | 106.0% | -0.1045% | -1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00035 | 295.4% | 0.1033% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | 0.13 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **24,278**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
