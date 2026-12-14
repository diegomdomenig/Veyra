# dx_insider_indirect__w21_z

Net open-market purchases (P - S value, no plan flag) through indirectly held accounts (family, trusts, foundations) over the last w sessions, over market cap [w=21, z].

Family D, catalogue idea IN10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -1.45 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0089 / -2.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.50 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.54 |
| Sharpe, gross, best half-life | -0.40 |
| **Sharpe, net of 5 bps/side** | **-0.66** |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -2.30% |
| daily turnover | 5.2% |
| cost-model cost a year | 1.25% |
| long leg / short leg excess return a year | -0.43% / -0.94% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.05 | -0.02 | -0.05 | -0.00 | -0.07 | -0.27 | -0.05 | -0.09 | -0.01 | 0.07 | 0.10 | 0.08 | 0.10 | -0.05 | 0.09 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | -0.54 | -5.46% | 2.49% | 19.8% |
| 2 | -0.90 | -0.51 | -4.31% | 1.60% | 12.7% |
| 5 | -0.91 | -0.56 | -3.84% | 1.21% | 9.6% |
| 10 | -0.88 | -0.57 | -3.28% | 0.91% | 7.2% |
| 20 | -0.66 | -0.40 | -2.30% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.20 | -0.24 | -0.14 | -0.14 | -0.20 | -0.10 | -0.03 | -0.05 | -0.09 | -0.08 | -0.14 | -0.21 | -0.14 | -0.11 | -0.18 | -0.18 | -0.17 | -0.06 | -0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.17 | -1.05 | -1.32 |
| 2013 | -0.95 | -0.01 | -0.31 |
| 2014 | -1.80 | -1.29 | -1.50 |
| 2015 | 0.24 | -1.21 | -1.48 |
| 2016 | -0.00 | 1.12 | 0.86 |
| 2017 | -0.32 | -1.81 | -2.09 |
| 2018 | 0.84 | -0.14 | -0.42 |
| 2019 | -0.63 | 1.27 | 1.02 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.46 | -0.27 | -0.08 |
