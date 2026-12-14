# dx_pt_rev_mom

Price-target revision momentum: mean log(new / old target) over target changes in the last w sessions minus the stock's own w-session log return (0 without changes) [w=21, rank].

Family D, catalogue idea AN2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0030 |
| IC information ratio, annualised | -0.53 |
| IC t-stat (Newey-West, 10 lags) | -1.48 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0098 / 1.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.70 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, best half-life | 0.85 |
| **Sharpe, net of 5 bps/side** | **0.56** |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.43 |
| annual return, net of 5 bps | 2.01% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year | 2.40% / 0.66% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.03 | 0.05 | -0.04 | 0.03 | 0.04 | 0.33 | -0.00 | 0.13 | 0.06 | -0.10 | -0.14 | -0.09 | -0.15 | 0.07 | 0.14 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.65 | -0.56% | 4.08% | 32.4% |
| 2 | 0.13 | 0.58 | 0.72% | 2.27% | 18.0% |
| 5 | 0.43 | 0.79 | 2.14% | 1.56% | 12.4% |
| 10 | 0.53 | 0.84 | 2.25% | 1.12% | 8.9% |
| 20 | 0.56 | 0.85 | 2.01% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.30 | -0.28 | -0.34 | -0.39 | -0.32 | -0.28 | -0.10 | -0.25 | -0.31 | -0.31 | -0.22 | -0.17 | -0.36 | -0.50 | -0.42 | -0.38 | -0.30 | -0.30 | -0.37 | -0.21 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.65 | 0.10 | -0.45 |
| 2013 | 0.58 | 1.60 | 1.34 |
| 2014 | -0.24 | -0.28 | -0.56 |
| 2015 | -0.67 | 1.01 | 0.77 |
| 2016 | -0.61 | 2.12 | 1.84 |
| 2017 | -1.14 | 1.50 | 1.22 |
| 2018 | -0.67 | -0.11 | -0.43 |
| 2019 | -0.32 | 0.27 | -0.02 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.30 | -0.22 |
