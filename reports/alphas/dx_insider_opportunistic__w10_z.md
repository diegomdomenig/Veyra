# dx_insider_opportunistic__w10_z

Opportunistic insiders' net open-market purchases (P - S value; owners who traded in each of the 3 previous years but never in one common month) over the last w sessions, over market cap [w=10, z].

Family D, catalogue idea IN2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.78 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0021 / 0.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.28** |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.70% |
| daily turnover | 5.3% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year | 0.47% / -0.24% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.09 | -0.12 | 0.01 | -0.02 | -0.04 | -0.51 | -0.06 | -0.30 | -0.03 | 0.16 | 0.24 | 0.18 | 0.30 | -0.14 | 0.34 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 0.51 | -2.18% | 3.57% | 28.3% |
| 2 | -0.43 | 0.36 | -1.29% | 2.11% | 16.8% |
| 5 | -0.38 | 0.23 | -1.05% | 1.44% | 11.4% |
| 10 | -0.36 | 0.11 | -0.94% | 0.99% | 7.9% |
| 20 | -0.28 | 0.08 | -0.70% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.21 | 0.20 | 0.18 | 0.18 | 0.24 | 0.20 | 0.18 | 0.14 | 0.27 | 0.28 | 0.36 | 0.31 | 0.24 | 0.36 | 0.34 | 0.29 | 0.24 | 0.20 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.59 | 0.86 | 0.44 |
| 2013 | 0.49 | 1.01 | 0.51 |
| 2014 | -0.16 | -0.91 | -1.39 |
| 2015 | 1.32 | -1.22 | -1.55 |
| 2016 | -1.00 | 1.66 | 1.25 |
| 2017 | 0.25 | -1.04 | -1.40 |
| 2018 | 0.12 | -0.09 | -0.38 |
| 2019 | 0.83 | 0.61 | 0.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.28 | 0.47 |
