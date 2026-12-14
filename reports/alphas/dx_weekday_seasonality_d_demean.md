# dx_weekday_seasonality_d_demean

Post-hoc diagnostic: weekday_seasonality (4 years) minus the stock's mean industry-relative return over the same window.

Family D, catalogue idea C1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.66 |
| IC t-stat (Newey-West, 10 lags) | 4.21 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.30 |
| Sharpe, gross, best half-life | 0.02 |
| **Sharpe, net of 5 bps/side** | **-2.35** |
| Sharpe, net, traded one session later | -2.65 |
| Sharpe, net of the cost model ($100M) | -3.57 |
| annual return, net of 5 bps | -4.36% |
| daily turnover | 33.0% |
| cost-model cost a year | 6.44% |
| long leg / short leg excess return a year | 0.21% / -0.18% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 80% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.02 | -0.08 | 0.04 | 0.03 | 0.01 | -0.02 | -0.01 | -0.07 | 0.00 | 0.00 | -0.01 | -0.03 | 0.03 | 0.06 | 0.02 | -2.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.84 | 1.30 | -16.92% | 18.70% | 148.4% |
| 2 | -8.90 | 0.87 | -14.87% | 16.08% | 127.6% |
| 5 | -6.30 | 0.34 | -11.21% | 11.56% | 91.8% |
| 10 | -3.97 | 0.08 | -7.33% | 7.23% | 57.4% |
| 20 | -2.35 | 0.02 | -4.36% | 4.15% | 33.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.03 | -0.45 | -0.14 | 0.16 | 0.40 | -0.11 | -0.35 | -0.06 | 0.27 | 0.29 | -0.14 | -0.32 | -0.14 | 0.26 | 0.33 | -0.29 | -0.18 | -0.12 | 0.31 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.36 | 0.46 | -2.39 |
| 2013 | 0.72 | 1.33 | -2.23 |
| 2014 | 0.75 | 0.92 | -2.17 |
| 2015 | 0.47 | 1.21 | -1.06 |
| 2016 | 0.56 | -0.28 | -2.17 |
| 2017 | 0.13 | -0.61 | -2.59 |
| 2018 | 0.58 | -1.18 | -3.44 |
| 2019 | 0.09 | -0.74 | -2.80 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.27 | 0.69 |
