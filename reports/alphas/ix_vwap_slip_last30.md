# ix_vwap_slip_last30

Minus log(official close / 15:30-16:00 VWAP of price-eligible trades).

Family J, catalogue idea A8,J16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0103 |
| IC information ratio, annualised | 3.68 |
| IC t-stat (Newey-West, 10 lags) | 8.04 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 2.74 |
| Sharpe, gross, best half-life | 1.37 |
| **Sharpe, net of 5 bps/side** | **-0.29** |
| Sharpe, net, traded one session later | -0.76 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 21.2% |
| cost-model cost a year | 4.12% |
| long leg / short leg excess return a year | 1.50% / 0.92% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.08 | -0.16 | 0.04 | 0.02 | -0.05 | -0.33 | -0.05 | -0.14 | 0.01 | 0.10 | 0.15 | 0.22 | 0.16 | -0.16 | 0.18 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.99 | 2.74 | -12.34% | 16.32% | 129.5% |
| 2 | -3.04 | 2.68 | -4.85% | 8.88% | 70.5% |
| 5 | -1.54 | 2.06 | -2.53% | 5.67% | 45.0% |
| 10 | -0.79 | 1.66 | -1.34% | 3.91% | 31.0% |
| 20 | -0.29 | 1.37 | -0.51% | 2.67% | 21.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.03 | 0.31 | 0.23 | 0.21 | 0.00 | -0.02 | 0.05 | -0.07 | 0.14 | 0.05 | -0.01 | 0.13 | 0.06 | 0.13 | 0.05 | 0.05 | 0.13 | 0.06 | 0.16 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 2.26 | 3.96 | 1.96 |
| 2013 | 2.15 | 2.10 | 0.20 |
| 2014 | 0.61 | 1.89 | 0.15 |
| 2015 | 0.43 | 0.24 | -1.29 |
| 2016 | 0.76 | 1.04 | -0.45 |
| 2017 | 0.25 | 0.07 | -1.44 |
| 2018 | 0.77 | 0.55 | -1.06 |
| 2019 | 1.02 | 1.91 | 0.22 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.82 | 0.73 | 1.56 |
