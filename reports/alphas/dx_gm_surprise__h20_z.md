# dx_gm_surprise__h20_z

Gross-margin surprise: seasonal difference of quarterly gross margin over the std of the previous 8 such differences, from availability, held h sessions [h=20, z].

Family D, catalogue idea EA17; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.34 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, best half-life | 0.15 |
| **Sharpe, net of 5 bps/side** | **-0.36** |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 4.8% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year | 0.55% / -0.31% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | 0.07 | 0.04 | -0.01 | -0.01 | 0.45 | -0.01 | 0.16 | 0.11 | -0.18 | -0.13 | -0.08 | -0.07 | 0.14 | 0.25 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.36 | 0.02 | -3.11% | 2.92% | 23.2% |
| 2 | -0.77 | 0.17 | -1.69% | 1.82% | 14.4% |
| 5 | -0.56 | 0.25 | -1.08% | 1.32% | 10.5% |
| 10 | -0.43 | 0.24 | -0.75% | 0.92% | 7.3% |
| 20 | -0.36 | 0.15 | -0.60% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.00 | -0.02 | 0.02 | -0.07 | -0.08 | -0.09 | -0.01 | -0.03 | -0.14 | -0.08 | -0.09 | -0.05 | 0.09 | 0.09 | 0.06 | 0.14 | 0.13 | 0.23 | 0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.31 | 0.76 | 0.27 |
| 2013 | -0.24 | -0.80 | -1.45 |
| 2014 | -0.23 | -0.96 | -1.57 |
| 2015 | -0.42 | 1.28 | 0.70 |
| 2016 | 0.66 | -1.38 | -1.85 |
| 2017 | 1.21 | 2.28 | 1.78 |
| 2018 | 0.08 | 0.92 | 0.46 |
| 2019 | -0.33 | -1.02 | -1.49 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.19 | 0.04 |
