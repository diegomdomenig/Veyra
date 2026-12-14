# dx_insider_opportunistic__w21_z

Opportunistic insiders' net open-market purchases (P - S value; owners who traded in each of the 3 previous years but never in one common month) over the last w sessions, over market cap [w=21, z].

Family D, catalogue idea IN2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 2.05 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, best half-life | -0.03 |
| **Sharpe, net of 5 bps/side** | **-0.38** |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year | 0.61% / -0.66% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.09 | -0.15 | 0.02 | -0.02 | -0.04 | -0.56 | -0.04 | -0.36 | -0.03 | 0.20 | 0.29 | 0.20 | 0.33 | -0.16 | 0.43 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.32 | -1.22% | 1.70% | 13.5% |
| 2 | -0.42 | 0.18 | -0.95% | 1.11% | 8.8% |
| 5 | -0.48 | 0.03 | -1.06% | 0.88% | 7.0% |
| 10 | -0.46 | -0.03 | -1.01% | 0.69% | 5.5% |
| 20 | -0.38 | -0.03 | -0.82% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.30 | 0.26 | 0.31 | 0.34 | 0.32 | 0.27 | 0.21 | 0.17 | 0.24 | 0.23 | 0.22 | 0.18 | 0.19 | 0.18 | 0.10 | 0.07 | 0.08 | 0.11 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.30 | 0.57 | 0.19 |
| 2013 | 0.78 | 0.50 | 0.03 |
| 2014 | -0.12 | -1.01 | -1.43 |
| 2015 | 1.07 | -1.71 | -2.04 |
| 2016 | -0.96 | 1.87 | 1.52 |
| 2017 | 0.21 | -0.98 | -1.35 |
| 2018 | 0.18 | -0.31 | -0.62 |
| 2019 | 0.80 | 0.67 | 0.40 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.27 | 0.38 |
