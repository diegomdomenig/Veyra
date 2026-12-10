# sue

Standardised unexpected EPS (seasonal random walk over 8 quarters), for 63 sessions after the 10-Q/10-K that reported it.

Family D, catalogue idea D12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 1.68 |
| IC t-stat (Newey-West, 10 lags) | 4.67 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, best half-life | -0.03 |
| **Sharpe, net of 5 bps/side** | **-0.45** |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.42% |
| long leg / short leg excess return a year | 0.37% / -0.43% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 80% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.12 | 0.02 | 0.02 | 0.03 | 0.01 | 0.47 | 0.04 | 0.24 | 0.07 | -0.19 | -0.21 | 0.02 | -0.18 | 0.23 | 0.32 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.98 | -0.19 | -1.37% | 0.85% | 6.8% |
| 2 | -0.53 | -0.02 | -0.72% | 0.45% | 3.5% |
| 5 | -0.52 | -0.04 | -0.71% | 0.41% | 3.2% |
| 10 | -0.49 | -0.04 | -0.68% | 0.38% | 3.0% |
| 20 | -0.45 | -0.03 | -0.63% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.44 | 0.44 | 0.45 | 0.45 | 0.45 | 0.44 | 0.44 | 0.43 | 0.43 | 0.41 | 0.39 | 0.36 | 0.36 | 0.35 | 0.38 | 0.37 | 0.36 | 0.37 | 0.38 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.77 | 0.19 | -0.22 |
| 2013 | 0.17 | -1.82 | -2.31 |
| 2014 | 0.37 | 0.33 | -0.19 |
| 2015 | 0.98 | 1.14 | 0.76 |
| 2016 | 0.15 | -0.17 | -0.59 |
| 2017 | 0.95 | 1.26 | 0.86 |
| 2018 | 0.14 | -0.88 | -1.29 |
| 2019 | 0.21 | -0.56 | -0.95 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.60 | 0.61 |
