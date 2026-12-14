# dx_insider_indirect__w63_z

Net open-market purchases (P - S value, no plan flag) through indirectly held accounts (family, trusts, foundations) over the last w sessions, over market cap [w=63, z].

Family D, catalogue idea IN10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.06 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.39 |
| Sharpe, gross, best half-life | -0.23 |
| **Sharpe, net of 5 bps/side** | **-0.46** |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -1.32% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year | -0.25% / -0.39% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.07 | -0.08 | -0.01 | -0.01 | -0.12 | -0.34 | 0.00 | -0.15 | -0.01 | 0.14 | 0.19 | 0.16 | 0.18 | -0.06 | 0.17 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | -0.39 | -2.40% | 0.98% | 7.8% |
| 2 | -0.78 | -0.47 | -2.32% | 0.67% | 5.3% |
| 5 | -0.75 | -0.48 | -2.22% | 0.56% | 4.4% |
| 10 | -0.64 | -0.39 | -1.88% | 0.48% | 3.8% |
| 20 | -0.46 | -0.23 | -1.32% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.17 | -0.17 | -0.12 | -0.13 | -0.10 | -0.07 | -0.10 | -0.10 | -0.07 | -0.08 | -0.04 | -0.05 | -0.04 | -0.04 | -0.05 | -0.04 | -0.02 | -0.03 | -0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.08 | 0.41 | 0.18 |
| 2013 | -0.71 | -1.12 | -1.38 |
| 2014 | -1.29 | -0.92 | -1.15 |
| 2015 | -0.72 | -1.21 | -1.45 |
| 2016 | 0.38 | 1.93 | 1.70 |
| 2017 | -0.26 | -1.74 | -1.98 |
| 2018 | 0.80 | -0.08 | -0.31 |
| 2019 | 0.35 | 0.53 | 0.32 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.14 | -0.08 |
