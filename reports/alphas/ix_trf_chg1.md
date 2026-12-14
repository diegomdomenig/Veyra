# ix_trf_chg1

Today's off-exchange (TRF) volume share minus its mean over the previous 63 sessions.

Family J, catalogue idea J16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.42 |
| IC t-stat (Newey-West, 10 lags) | 4.04 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.24 |
| Sharpe, gross, best half-life | 0.66 |
| **Sharpe, net of 5 bps/side** | **-0.97** |
| Sharpe, net, traded one session later | -1.13 |
| Sharpe, net of the cost model ($100M) | -1.47 |
| annual return, net of 5 bps | -1.36% |
| daily turnover | 16.2% |
| cost-model cost a year | 2.73% |
| long leg / short leg excess return a year | 0.68% / 0.24% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.10 | -0.04 | 0.02 | -0.04 | 0.02 | -0.14 | -0.03 | -0.09 | 0.22 | 0.06 | 0.08 | 0.03 | 0.08 | -0.07 | 0.11 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.78 | 1.24 | -12.57% | 13.76% | 109.2% |
| 2 | -3.91 | 1.20 | -5.09% | 6.40% | 50.8% |
| 5 | -2.08 | 1.03 | -2.78% | 3.90% | 30.9% |
| 10 | -1.33 | 0.86 | -1.81% | 2.72% | 21.6% |
| 20 | -0.97 | 0.66 | -1.36% | 2.04% | 16.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | -0.02 | -0.06 | -0.08 | -0.10 | -0.09 | -0.08 | -0.03 | 0.03 | 0.05 | -0.01 | 0.02 | -0.01 | -0.05 | 0.00 | 0.05 | -0.03 | -0.13 | 0.09 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.21 | -0.51 | -2.09 |
| 2013 | 0.69 | 2.17 | 0.43 |
| 2014 | 0.14 | 1.04 | -0.64 |
| 2015 | 0.36 | 0.64 | -1.07 |
| 2016 | -0.03 | 0.92 | -0.46 |
| 2017 | -0.18 | -0.48 | -2.45 |
| 2018 | 0.09 | 0.05 | -1.67 |
| 2019 | 1.18 | 1.30 | -0.19 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.31 | 0.30 |
