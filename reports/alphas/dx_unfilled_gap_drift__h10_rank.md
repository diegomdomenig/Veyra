# dx_unfilled_gap_drift__h10_rank

Linearly decayed H-session mean of z(overnight gap) x unfilled share x abnormal dollar volume [H=10, rank].

Family D, catalogue idea P5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0027 |
| IC information ratio, annualised | -0.76 |
| IC t-stat (Newey-West, 10 lags) | -1.97 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, best half-life | -0.43 |
| **Sharpe, net of 5 bps/side** | **-1.03** |
| Sharpe, net, traded one session later | -1.00 |
| Sharpe, net of the cost model ($100M) | -1.13 |
| annual return, net of 5 bps | -2.44% |
| daily turnover | 9.2% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year | -0.43% / -0.59% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.23 | 0.07 | 0.05 | 0.06 | -0.03 | 0.65 | 0.22 | 0.26 | 0.13 | -0.24 | -0.27 | -0.24 | -0.23 | 0.13 | 0.55 | -1.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.18 | -0.35 | -5.82% | 4.93% | 39.1% |
| 2 | -2.06 | -0.37 | -3.79% | 2.85% | 22.6% |
| 5 | -1.78 | -0.58 | -3.44% | 2.08% | 16.5% |
| 10 | -1.46 | -0.60 | -3.07% | 1.57% | 12.4% |
| 20 | -1.03 | -0.43 | -2.44% | 1.16% | 9.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.27 | -0.00 | -0.02 | -0.05 | -0.01 | 0.03 | 0.07 | -0.00 | 0.07 | 0.12 | 0.10 | 0.11 | 0.15 | 0.14 | 0.12 | -0.02 | -0.02 | -0.05 | -0.03 | -0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.38 | -2.49 | -3.20 |
| 2013 | -0.21 | 0.14 | -0.52 |
| 2014 | -0.49 | 0.41 | -0.22 |
| 2015 | -0.07 | 1.71 | 1.25 |
| 2016 | -0.55 | -2.81 | -3.49 |
| 2017 | -0.09 | 0.17 | -0.45 |
| 2018 | -0.41 | -0.23 | -0.78 |
| 2019 | 0.00 | -1.25 | -1.82 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.34 | -0.53 |
