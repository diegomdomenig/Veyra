# dx_insider_trait__w42_z

Insider trades (P/S, no plan flag) signed and weighted by the trader's past pre-earnings skill (mean signed 2-session abnormal announcement return after their trades in the 21 sessions before announcements, shrunk by 3); summed over trades known in the last w sessions [w=42, z].

Family D, catalogue idea IN5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.80 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 81% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.05 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, best half-life | -0.22 |
| **Sharpe, net of 5 bps/side** | **-0.55** |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -1.18% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year | -0.11% / -0.37% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.01 | -0.04 | 0.00 | 0.02 | -0.00 | 0.05 | 0.00 | 0.13 | -0.01 | -0.04 | -0.01 | -0.00 | -0.00 | 0.10 | 0.03 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.03 | -0.36 | -2.27% | 1.24% | 9.8% |
| 2 | -0.93 | -0.44 | -2.06% | 0.84% | 6.7% |
| 5 | -0.85 | -0.43 | -1.89% | 0.68% | 5.4% |
| 10 | -0.73 | -0.36 | -1.61% | 0.57% | 4.5% |
| 20 | -0.55 | -0.22 | -1.18% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.06 | 0.05 | 0.04 | 0.01 | 0.02 | -0.01 | -0.07 | -0.04 | -0.04 | -0.02 | -0.01 | -0.03 | -0.03 | -0.06 | -0.07 | -0.04 | -0.01 | -0.07 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.20 | -0.93 | -1.27 |
| 2013 | 0.06 | -0.71 | -1.12 |
| 2014 | 0.48 | 1.40 | 1.02 |
| 2015 | 0.76 | 0.15 | -0.18 |
| 2016 | 0.18 | -0.30 | -0.61 |
| 2017 | -0.03 | 0.41 | 0.05 |
| 2018 | -0.37 | 0.18 | -0.11 |
| 2019 | -0.46 | -1.63 | -1.90 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | -0.12 | 0.28 |
