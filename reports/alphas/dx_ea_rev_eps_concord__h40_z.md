# dx_ea_rev_eps_concord__h40_z

EPS / revenue surprise concordance at the release: +1 both beat, -1 both miss, -0.25 EPS beat with revenue miss, +0.25 the reverse; linear decay over h sessions [h=40, z].

Family D, catalogue idea EA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.67 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | 0.0056 / 3.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.53 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, best half-life | 0.10 |
| **Sharpe, net of 5 bps/side** | **-0.25** |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year | -0.38% / 0.57% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | 0.07 | 0.03 | 0.02 | 0.07 | 0.40 | 0.03 | 0.20 | 0.01 | -0.16 | -0.12 | -0.14 | -0.20 | 0.10 | 0.19 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | -0.20 | -2.47% | 1.64% | 13.0% |
| 2 | -0.70 | -0.19 | -1.93% | 1.17% | 9.3% |
| 5 | -0.53 | -0.07 | -1.36% | 0.93% | 7.4% |
| 10 | -0.35 | 0.05 | -0.84% | 0.71% | 5.6% |
| 20 | -0.25 | 0.10 | -0.56% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.19 | 0.16 | 0.22 | 0.22 | 0.22 | 0.26 | 0.23 | 0.20 | 0.17 | 0.16 | 0.22 | 0.25 | 0.22 | 0.18 | 0.18 | 0.23 | 0.19 | 0.11 | 0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.60 | -1.58 | -1.77 |
| 2013 | 0.18 | 0.67 | 0.08 |
| 2014 | 0.36 | 1.89 | 1.29 |
| 2015 | 0.56 | 2.86 | 2.45 |
| 2016 | 0.39 | -1.81 | -2.27 |
| 2017 | -0.28 | 1.89 | 1.37 |
| 2018 | 0.05 | 1.74 | 1.29 |
| 2019 | 0.01 | -1.12 | -1.49 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.20 | 0.40 |
