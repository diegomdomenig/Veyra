# rx_comp_any_leadlag_1d

Any-mention graph (contrast; every universe firm named in i's 10-K Item 1/1A): today's mean residual return of the named firms (propagation, 1 day).

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 3.61 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.73 |
| Sharpe, gross, best half-life | 0.51 |
| **Sharpe, net of 5 bps/side** | **-1.68** |
| Sharpe, net, traded one session later | -1.94 |
| Sharpe, net of the cost model ($100M) | -2.78 |
| annual return, net of 5 bps | -2.76% |
| daily turnover | 26.5% |
| cost-model cost a year | 5.17% |
| long leg / short leg excess return a year | 0.65% / 0.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 80% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.17 | -0.01 | 0.04 | 0.05 | -0.04 | 0.26 | 0.25 | 0.11 | 0.02 | -0.13 | -0.15 | -0.09 | -0.08 | 0.11 | 0.16 | -1.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.64 | 1.73 | -14.40% | 17.03% | 135.2% |
| 2 | -4.99 | 1.06 | -7.89% | 9.32% | 74.0% |
| 5 | -3.57 | 0.63 | -5.63% | 6.38% | 50.6% |
| 10 | -2.62 | 0.45 | -4.18% | 4.64% | 36.8% |
| 20 | -1.68 | 0.51 | -2.76% | 3.34% | 26.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.01 | -0.10 | -0.05 | 0.10 | -0.16 | -0.22 | 0.00 | 0.11 | 0.05 | -0.03 | -0.05 | 0.10 | 0.03 | -0.02 | 0.08 | -0.02 | 0.11 | 0.17 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.62 | 0.20 | -2.53 |
| 2013 | 0.71 | 1.15 | -1.51 |
| 2014 | 0.76 | 1.22 | -0.93 |
| 2015 | 0.17 | 0.32 | -1.57 |
| 2016 | 0.19 | 0.80 | -1.11 |
| 2017 | 0.48 | 0.74 | -1.32 |
| 2018 | 0.04 | -0.64 | -2.75 |
| 2019 | 0.30 | 0.26 | -2.12 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.39 | 0.13 |
