# dx_insider_opportunistic__w21_z

Opportunistic insiders' net open-market purchases (P - S value; owners who traded in each of the 3 previous years but never in one common month) over the last w sessions, over market cap [w=21, z].

Family D, catalogue idea IN2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.07 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | -0.0025 / -1.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.55 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.24** |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 4.3% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year | 0.38% / -0.16% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.10 | -0.12 | 0.02 | -0.03 | -0.05 | -0.51 | -0.05 | -0.29 | -0.02 | 0.17 | 0.24 | 0.18 | 0.30 | -0.13 | 0.34 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | 0.21 | -1.74% | 2.08% | 16.5% |
| 2 | -0.42 | 0.13 | -1.18% | 1.29% | 10.2% |
| 5 | -0.43 | 0.02 | -1.17% | 0.98% | 7.8% |
| 10 | -0.37 | 0.00 | -0.98% | 0.74% | 5.9% |
| 20 | -0.24 | 0.08 | -0.60% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.23 | 0.20 | 0.27 | 0.37 | 0.30 | 0.26 | 0.22 | 0.13 | 0.22 | 0.22 | 0.18 | 0.12 | 0.09 | 0.09 | 0.04 | 0.02 | 0.06 | 0.02 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.14 | 0.50 | 0.16 |
| 2013 | 0.51 | 0.05 | -0.36 |
| 2014 | -0.55 | -0.55 | -0.93 |
| 2015 | 1.65 | -0.89 | -1.19 |
| 2016 | -1.11 | 1.60 | 1.29 |
| 2017 | 0.09 | -0.81 | -1.15 |
| 2018 | 0.22 | -0.06 | -0.33 |
| 2019 | 0.42 | 0.52 | 0.27 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.21 | 0.31 |
