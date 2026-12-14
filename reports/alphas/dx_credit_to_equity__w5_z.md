# dx_credit_to_equity__w5_z

Credit to equity: beta of the SIC2-relative return on the credit return (HYG minus IEF, residual on SPY) x that credit return over the last 5 sessions x leverage rank (liabilities/assets) [w=5, z].

Family D, catalogue idea L9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.85 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, best half-life | 0.53 |
| **Sharpe, net of 5 bps/side** | **-0.24** |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -0.67% |
| daily turnover | 15.2% |
| cost-model cost a year | 3.84% |
| long leg / short leg excess return a year | 0.72% / 0.77% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.14 | 0.06 | 0.05 | -0.03 | -0.01 | 0.17 | 0.08 | 0.09 | 0.02 | -0.05 | -0.15 | -0.11 | -0.18 | 0.09 | 0.09 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.28 | 0.65 | -3.90% | 5.59% | 44.4% |
| 2 | -1.29 | 0.25 | -3.84% | 4.33% | 34.4% |
| 5 | -1.03 | 0.21 | -3.06% | 3.43% | 27.2% |
| 10 | -0.58 | 0.43 | -1.71% | 2.72% | 21.6% |
| 20 | -0.24 | 0.53 | -0.67% | 1.92% | 15.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | -0.01 | -0.23 | -0.11 | -0.33 | -0.25 | -0.11 | -0.13 | -0.15 | -0.19 | -0.10 | 0.05 | 0.01 | 0.10 | -0.02 | 0.05 | -0.05 | 0.01 | 0.05 | 0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.11 | 0.70 | -0.48 |
| 2013 | -0.33 | 0.25 | -1.01 |
| 2014 | 0.28 | 0.20 | -0.80 |
| 2015 | 0.42 | -0.60 | -1.38 |
| 2016 | 0.43 | 2.37 | 1.88 |
| 2017 | 0.29 | -0.90 | -1.62 |
| 2018 | 0.47 | 1.09 | 0.21 |
| 2019 | 0.30 | 0.76 | 0.25 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.23 | 0.13 |
