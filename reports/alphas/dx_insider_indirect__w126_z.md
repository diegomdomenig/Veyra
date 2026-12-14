# dx_insider_indirect__w126_z

Net open-market purchases (P - S value, no plan flag) through indirectly held accounts (family, trusts, foundations) over the last w sessions, over market cap [w=126, z].

Family D, catalogue idea IN10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.42 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 74% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.74 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, best half-life | -0.08 |
| **Sharpe, net of 5 bps/side** | **-0.29** |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year | 0.07% / -0.28% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | -0.03 | -0.01 | 0.01 | -0.09 | -0.29 | 0.05 | -0.12 | 0.01 | 0.09 | 0.09 | 0.08 | 0.08 | -0.02 | 0.10 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | -0.26 | -1.73% | 0.66% | 5.2% |
| 2 | -0.52 | -0.29 | -1.65% | 0.48% | 3.8% |
| 5 | -0.47 | -0.25 | -1.47% | 0.43% | 3.4% |
| 10 | -0.39 | -0.18 | -1.21% | 0.39% | 3.1% |
| 20 | -0.29 | -0.08 | -0.87% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.15 | 0.15 | 0.14 | 0.17 | 0.17 | 0.18 | 0.17 | 0.18 | 0.17 | 0.19 | 0.16 | 0.15 | 0.15 | 0.15 | 0.12 | 0.17 | 0.14 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.47 | -0.00 | -0.20 |
| 2013 | -0.33 | -0.54 | -0.77 |
| 2014 | -1.47 | -1.92 | -2.11 |
| 2015 | 0.50 | 0.15 | -0.04 |
| 2016 | 0.25 | 1.16 | 0.96 |
| 2017 | -0.00 | -0.64 | -0.86 |
| 2018 | 0.75 | -0.66 | -0.87 |
| 2019 | 0.49 | 1.62 | 1.42 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.19 | 0.19 |
