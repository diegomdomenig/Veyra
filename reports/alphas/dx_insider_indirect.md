# dx_insider_indirect

Net open-market purchases (P - S value, no plan flag) through indirectly held accounts (family, trusts, foundations) over the last w sessions, over market cap [w=63, rank].

Family D, catalogue idea IN10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.41 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | -0.0053 / -2.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.43 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.55 |
| Sharpe, gross, best half-life | -0.43 |
| **Sharpe, net of 5 bps/side** | **-0.77** |
| Sharpe, net, traded one session later | -0.75 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -1.39% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | -0.01% / -0.75% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.13 | -0.09 | -0.05 | -0.03 | -0.08 | -0.52 | -0.05 | -0.22 | 0.02 | 0.23 | 0.28 | 0.16 | 0.29 | -0.15 | 0.35 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | -0.55 | -1.92% | 0.70% | 5.5% |
| 2 | -1.12 | -0.68 | -1.99% | 0.53% | 4.2% |
| 5 | -1.09 | -0.69 | -1.95% | 0.46% | 3.7% |
| 10 | -0.98 | -0.61 | -1.76% | 0.42% | 3.3% |
| 20 | -0.77 | -0.43 | -1.39% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.14 | 0.14 | 0.17 | 0.19 | 0.18 | 0.20 | 0.20 | 0.22 | 0.23 | 0.22 | 0.20 | 0.22 | 0.23 | 0.26 | 0.22 | 0.22 | 0.22 | 0.21 | 0.21 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.21 | -0.11 | -0.49 |
| 2013 | 0.29 | 0.00 | -0.45 |
| 2014 | 0.18 | -0.76 | -1.16 |
| 2015 | 0.11 | -1.54 | -1.86 |
| 2016 | -0.26 | 1.03 | 0.69 |
| 2017 | 0.25 | -1.82 | -2.17 |
| 2018 | 0.26 | -1.16 | -1.47 |
| 2019 | 0.27 | 0.75 | 0.47 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.24 | -0.00 |
