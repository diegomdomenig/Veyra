# dx_customer_conc_change__h63_z

Major-customer change: change in the largest 10%-customer share (10-K text) against the previous fiscal year, held h sessions after the 10-K [h=63, z].

Family D, catalogue idea SG3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 0.88 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, best half-life | 0.33 |
| **Sharpe, net of 5 bps/side** | **0.17** |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year | -2.18% / 3.58% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 2% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.04 | -0.03 | -0.01 | -0.00 | 0.05 | -0.04 | -0.01 | -0.04 | -0.02 | 0.02 | 0.01 | 0.05 | 0.01 | -0.09 | 0.02 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.44 | 0.54% | 1.31% | 10.4% |
| 2 | 0.16 | 0.32 | 0.68% | 0.44% | 3.5% |
| 5 | 0.17 | 0.33 | 0.77% | 0.41% | 3.3% |
| 10 | 0.12 | 0.26 | 0.52% | 0.40% | 3.1% |
| 20 | -0.01 | 0.13 | -0.07% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.22 | 0.39 | 0.48 | 0.35 | 0.44 | 0.47 | 0.60 | 0.78 | 0.76 | 0.93 | 0.73 | 0.66 | 0.61 | 0.73 | 0.79 | 0.63 | 0.67 | 0.57 | 0.77 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.45 | -0.13 | -0.26 |
| 2013 | -1.05 | -2.14 | -2.32 |
| 2014 | -1.09 | 0.19 | 0.01 |
| 2015 | 1.81 | 1.90 | 1.76 |
| 2016 | 1.41 | 0.07 | -0.06 |
| 2017 | 1.57 | -0.23 | -0.43 |
| 2018 | 2.26 | 2.19 | 2.03 |
| 2019 | -3.37 | 0.15 | 0.02 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
