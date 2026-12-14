# dx_insider_hedge__h60_z

Minus the number of insiders filing an equity-swap / hedge-flagged Form 4 line in the last h sessions [h=60, z].

Family D, catalogue idea IN11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0467 |
| IC information ratio, annualised | -9.68 |
| IC t-stat (Newey-West, 10 lags) | -2.66 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, best half-life | 0.20 |
| **Sharpe, net of 5 bps/side** | **0.09** |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 0.3% |
| cost-model cost a year | 0.11% |
| long leg / short leg excess return a year | -0.06% / 0.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 0% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | 0.05 | 0.02 | -0.01 | -0.06 | -0.00 | -0.01 | 0.01 | -0.01 | -0.00 | 0.02 | 0.01 | 0.01 | 0.03 | 0.01 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.20 | 0.03% | 0.04% | 0.3% |
| 2 | 0.06 | 0.21 | 0.23% | 0.31% | 2.5% |
| 5 | 0.06 | 0.21 | 0.21% | 0.31% | 2.5% |
| 10 | 0.06 | 0.21 | 0.20% | 0.31% | 2.4% |
| 20 | 0.05 | 0.20 | 0.20% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -4.67 | -6.20 | -7.04 | -0.52 | 0.81 | 5.64 | 1.31 | -2.46 | 0.22 | 0.26 | 0.36 | -3.52 | -3.51 | 0.03 | 3.71 | 4.76 | 2.16 | -1.39 | -1.70 | -2.84 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -10.13 | 0.57 | 0.44 |
| 2013 | nan | n/a | n/a |
| 2014 | nan | n/a | n/a |
| 2015 | nan | n/a | n/a |
| 2016 | nan | n/a | n/a |
| 2017 | nan | n/a | n/a |
| 2018 | nan | n/a | n/a |
| 2019 | -0.59 | 0.14 | -0.39 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -7.56 | -6.30 | -3.20 |
