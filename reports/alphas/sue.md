# sue

Standardised unexpected EPS (seasonal random walk over 8 quarters), for 63 sessions after the 10-Q/10-K that reported it.

Family D, catalogue idea D12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 2.16 |
| IC t-stat (Newey-West, 10 lags) | 6.01 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, best half-life | 0.03 |
| **Sharpe, net of 5 bps/side** | **-0.39** |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.42% |
| long leg / short leg excess return a year | 0.45% / -0.43% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 82% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.13 | 0.02 | 0.02 | 0.03 | -0.00 | 0.48 | 0.05 | 0.24 | 0.07 | -0.19 | -0.22 | 0.02 | -0.17 | 0.23 | 0.32 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | 0.24 | -0.67% | 0.75% | 5.9% |
| 2 | -0.39 | 0.11 | -0.53% | 0.44% | 3.5% |
| 5 | -0.42 | 0.06 | -0.57% | 0.40% | 3.2% |
| 10 | -0.41 | 0.04 | -0.57% | 0.37% | 2.9% |
| 20 | -0.39 | 0.03 | -0.55% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.51 | 0.49 | 0.47 | 0.45 | 0.47 | 0.48 | 0.46 | 0.45 | 0.45 | 0.45 | 0.47 | 0.46 | 0.42 | 0.41 | 0.40 | 0.38 | 0.37 | 0.35 | 0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.75 | 0.12 | -0.28 |
| 2013 | 0.35 | -1.79 | -2.28 |
| 2014 | 0.44 | 0.30 | -0.22 |
| 2015 | 1.30 | 1.25 | 0.86 |
| 2016 | 0.19 | -0.10 | -0.51 |
| 2017 | 1.05 | 1.36 | 0.96 |
| 2018 | 0.39 | -0.70 | -1.11 |
| 2019 | 0.31 | -0.52 | -0.91 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.67 | 0.79 |
