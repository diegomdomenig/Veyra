# dx_insider_indirect__w63_z

Net open-market purchases (P - S value, no plan flag) through indirectly held accounts (family, trusts, foundations) over the last w sessions, over market cap [w=63, z].

Family D, catalogue idea IN10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.08 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | -0.0030 / -1.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.27 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.45 |
| Sharpe, gross, best half-life | -0.32 |
| **Sharpe, net of 5 bps/side** | **-0.53** |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -1.75% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year | -0.37% / -0.67% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.06 | -0.03 | -0.04 | -0.00 | -0.07 | -0.27 | -0.01 | -0.10 | -0.02 | 0.10 | 0.10 | 0.11 | 0.10 | -0.02 | 0.09 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | -0.45 | -2.84% | 1.01% | 8.0% |
| 2 | -0.80 | -0.53 | -2.80% | 0.70% | 5.6% |
| 5 | -0.79 | -0.54 | -2.74% | 0.59% | 4.7% |
| 10 | -0.68 | -0.46 | -2.36% | 0.52% | 4.1% |
| 20 | -0.53 | -0.32 | -1.75% | 0.45% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.20 | -0.17 | -0.14 | -0.16 | -0.16 | -0.09 | -0.11 | -0.08 | -0.07 | -0.09 | -0.02 | 0.00 | 0.04 | 0.05 | 0.01 | 0.05 | 0.07 | 0.09 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.16 | 0.13 | -0.06 |
| 2013 | -0.78 | -0.63 | -0.87 |
| 2014 | -1.41 | -2.11 | -2.30 |
| 2015 | 0.01 | -1.21 | -1.43 |
| 2016 | 0.58 | 1.37 | 1.17 |
| 2017 | -0.51 | -1.11 | -1.32 |
| 2018 | 0.55 | -0.07 | -0.29 |
| 2019 | 0.06 | 1.07 | 0.88 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.19 | -0.15 |
