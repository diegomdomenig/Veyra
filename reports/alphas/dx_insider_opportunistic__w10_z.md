# dx_insider_opportunistic__w10_z

Opportunistic insiders' net open-market purchases (P - S value; owners who traded in each of the 3 previous years but never in one common month) over the last w sessions, over market cap [w=10, z].

Family D, catalogue idea IN2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.94 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, best half-life | 0.06 |
| **Sharpe, net of 5 bps/side** | **-0.35** |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 5.0% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year | 0.68% / -0.54% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.09 | -0.16 | 0.02 | -0.01 | -0.03 | -0.56 | -0.04 | -0.35 | -0.03 | 0.20 | 0.29 | 0.20 | 0.34 | -0.16 | 0.44 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.89 | 0.51 | -2.03% | 2.93% | 23.3% |
| 2 | -0.48 | 0.45 | -1.09% | 1.86% | 14.8% |
| 5 | -0.42 | 0.30 | -0.92% | 1.34% | 10.6% |
| 10 | -0.39 | 0.16 | -0.85% | 0.94% | 7.5% |
| 20 | -0.35 | 0.06 | -0.76% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.28 | 0.27 | 0.28 | 0.33 | 0.42 | 0.30 | 0.27 | 0.17 | 0.26 | 0.23 | 0.31 | 0.29 | 0.31 | 0.36 | 0.36 | 0.28 | 0.26 | 0.19 | 0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.35 | 1.01 | 0.57 |
| 2013 | 0.80 | 0.77 | 0.23 |
| 2014 | 0.11 | -1.42 | -1.94 |
| 2015 | 0.87 | -1.53 | -1.91 |
| 2016 | -1.09 | 2.04 | 1.58 |
| 2017 | 0.30 | -1.18 | -1.59 |
| 2018 | 0.28 | -0.48 | -0.83 |
| 2019 | 0.79 | 1.25 | 0.91 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.28 | 0.33 |
