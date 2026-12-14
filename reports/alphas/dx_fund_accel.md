# dx_fund_accel

Earnings acceleration: [(NI_q - NI_q-4) - (NI_q-1 - NI_q-5)] / market cap when the quarter's net income becomes available, held h sessions [h=40, rank].

Family D, catalogue idea EA5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.60 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, best half-life | 0.09 |
| **Sharpe, net of 5 bps/side** | **-0.63** |
| Sharpe, net, traded one session later | -0.72 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 4.5% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year | 0.39% / -0.29% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.09 | 0.02 | -0.01 | 0.00 | 0.01 | 0.15 | 0.02 | 0.01 | 0.01 | -0.07 | -0.06 | -0.07 | -0.06 | -0.00 | 0.04 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | 0.70 | -1.17% | 1.79% | 14.2% |
| 2 | -0.82 | 0.43 | -0.95% | 1.20% | 9.6% |
| 5 | -0.71 | 0.33 | -0.78% | 0.89% | 7.1% |
| 10 | -0.69 | 0.19 | -0.74% | 0.69% | 5.5% |
| 20 | -0.63 | 0.09 | -0.71% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.21 | 0.18 | 0.17 | 0.14 | 0.18 | 0.20 | 0.19 | 0.21 | 0.20 | 0.18 | 0.21 | 0.16 | 0.12 | 0.09 | 0.06 | 0.05 | 0.10 | 0.06 | 0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.03 | -1.00 | -1.70 |
| 2013 | 0.70 | -0.97 | -1.82 |
| 2014 | 0.03 | 0.77 | -0.01 |
| 2015 | 0.49 | 0.85 | 0.19 |
| 2016 | 0.45 | 0.22 | -0.43 |
| 2017 | 0.30 | 0.87 | 0.09 |
| 2018 | -0.18 | -1.12 | -1.87 |
| 2019 | 0.09 | 0.95 | 0.24 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.16 | 0.47 |
