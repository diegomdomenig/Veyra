# dx_ea_rev_eps_concord

EPS / revenue surprise concordance at the release: +1 both beat, -1 both miss, -0.25 EPS beat with revenue miss, +0.25 the reverse; linear decay over h sessions [h=40, rank].

Family D, catalogue idea EA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 2.37 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | 0.0053 / 2.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.47 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, best half-life | 0.13 |
| **Sharpe, net of 5 bps/side** | **-0.21** |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year | -0.38% / 0.65% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | 0.09 | 0.03 | 0.00 | 0.07 | 0.39 | 0.03 | 0.19 | 0.00 | -0.16 | -0.11 | -0.14 | -0.20 | 0.12 | 0.19 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | -0.17 | -2.44% | 1.71% | 13.6% |
| 2 | -0.71 | -0.17 | -1.88% | 1.16% | 9.2% |
| 5 | -0.47 | -0.01 | -1.17% | 0.88% | 7.0% |
| 10 | -0.28 | 0.11 | -0.66% | 0.66% | 5.2% |
| 20 | -0.21 | 0.13 | -0.46% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.22 | 0.18 | 0.25 | 0.26 | 0.30 | 0.30 | 0.30 | 0.24 | 0.22 | 0.19 | 0.26 | 0.32 | 0.29 | 0.22 | 0.23 | 0.26 | 0.26 | 0.19 | 0.21 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.86 | -1.45 | -1.64 |
| 2013 | 0.17 | 0.58 | -0.01 |
| 2014 | 0.13 | 1.86 | 1.25 |
| 2015 | 0.73 | 3.20 | 2.76 |
| 2016 | 0.58 | -2.13 | -2.62 |
| 2017 | -0.11 | 1.89 | 1.39 |
| 2018 | 0.16 | 1.82 | 1.38 |
| 2019 | 0.05 | -0.83 | -1.18 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.26 | 0.43 |
