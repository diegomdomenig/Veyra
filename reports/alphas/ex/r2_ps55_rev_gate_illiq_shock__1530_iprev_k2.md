# r2_ps55_rev_gate_illiq_shock__1530_iprev_k2

__1530_gate_iprev with k = 2.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.37** |
| Sharpe, gross, unsmoothed | 2.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.35 / 2.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.46 / 2.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 11% / 0% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 3.22 |
| IC t-stat (Newey-West, 10 lags) | 9.63 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 9.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 7.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -9.81 |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -2.69 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 14.3% |
| cost-model cost a year | 5.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.67% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.37 | 2.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.37 | 2.18 |
| residual Sharpe after momentum and reversal | 2.35 | 2.20 |
| Sharpe, gross, returns clipped at ±30% | 2.46 | 2.24 |
| rank IC x 100 | 0.47 | 0.48 |
| IC t-stat | 9.63 | 8.82 |
| P&L t-stat, gross, unsmoothed | 7.43 | 6.70 |
| Sharpe, gross, best-net half-life | 0.96 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.48 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.37 | **2.35** | -0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | 2.37 | 2.35 | -0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.03 | 0.10 | -0.07 | 0.00 | 0.03 | 0.10 | 0.07 | -0.03 | 0.08 | 0.00 | 0.00 | -0.01 | 0.01 | 0.01 | 0.05 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.81 | 2.37 | -10.44% | 12.71% | 100.9% |
| 2 | -4.93 | 2.00 | -5.75% | 7.83% | 62.2% |
| 5 | -3.14 | 1.60 | -3.72% | 5.36% | 42.6% |
| 10 | -2.14 | 1.29 | -2.59% | 3.91% | 31.0% |
| 20 | -1.34 | 1.10 | -1.70% | 2.85% | 22.6% |
| 40 | -0.72 | 1.01 | -0.98% | 2.11% | 16.7% |
| 60 | -0.44 | 0.96 | -0.65% | 1.80% | 14.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.18 | 0.09 | 0.07 | -0.05 | 0.01 | 0.00 | 0.05 | -0.01 | -0.09 | 0.00 | 0.03 | -0.06 | -0.04 | -0.01 | -0.03 | -0.00 | 0.03 | -0.05 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.61 | 3.30 | -11.92 | 3.30 | -11.92 | 1.14 | -0.26 |
| 2013 | 0.81 | 4.36 | -11.61 | 4.36 | -11.61 | 0.45 | -1.50 |
| 2014 | 0.72 | 4.75 | -10.36 | 4.75 | -10.36 | 2.09 | 0.88 |
| 2015 | 0.37 | 1.58 | -10.97 | 1.58 | -10.97 | -0.79 | -2.44 |
| 2016 | 0.41 | 1.85 | -9.33 | 1.85 | -9.33 | 3.17 | 1.70 |
| 2017 | 0.41 | 3.77 | -11.24 | 3.77 | -11.24 | 0.82 | -0.88 |
| 2018 | 0.29 | 2.37 | -11.47 | 2.37 | -11.47 | 1.49 | -0.26 |
| 2019 | 0.34 | 1.17 | -12.35 | 1.17 | -12.35 | 0.09 | -1.33 |
| 2020 | 0.50 | 1.92 | -6.26 | 1.92 | -6.26 | 0.10 | -1.09 |
| 2021 | 0.28 | 1.04 | -8.81 | 1.04 | -8.81 | 1.01 | -0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.37

- Top 1% of name-days: 28% of the gross P&L (11% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 2.46 (return a year 2.50% against 2.52%).
- Against the market: long side 1.16% a year (Sharpe 1.71), short side 1.35% (Sharpe 2.20; positive = its names lagged the market); long share 46%. Raw: long 9.05%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.46% | 2.06 | 0.33 |
| mid | 25% | 0.63% | 0.92 | 0.34 |
| high | 17% | 0.43% | 0.73 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WPXw@2011-12-12 |  | 0.042% | 1.7% | 1953 |
| ITCI@2014-01-31 | ITCI | -0.040% | -1.6% | 1595 |
| ICPT@2012-10-11 | ICPT | 0.038% | 1.5% | 2009 |
| UNT@2004-01-02 | UNT | -0.032% | -1.3% | 1929 |
| NVAX@2004-01-02 | NVAX | -0.031% | -1.2% | 980 |
| ZONA@2004-01-02 | RPRX | 0.030% | 1.2% | 674 |
| SNTA@2007-02-06 | MDGL | 0.028% | 1.1% | 1319 |
| RF@2004-01-02 | RF | -0.027% | -1.1% | 2496 |
| OSTK@2004-01-02 | OSTK | 0.027% | 1.1% | 2180 |
| OLG@2004-01-02 | BRS | -0.027% | -1.1% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00102 | 281.1% | 0.2858% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00102 | 193.5% | -0.1975% | -0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00104 | 168.1% | 0.1749% | 0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00120 | 124.5% | 0.1497% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00064 | 230.9% | 0.1467% | 0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00062 | 199.7% | -0.1241% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00074 | 145.0% | 0.1078% | 0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00069 | 151.2% | 0.1039% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00104 | 99.8% | -0.1036% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00077 | 130.4% | -0.1007% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.72 | 0.45 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **60,034**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
