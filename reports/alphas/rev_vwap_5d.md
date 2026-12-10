# rev_vwap_5d

Minus the 5-session VWAP-to-VWAP return.

Family A, catalogue idea A1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 1.68 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.62 |
| Sharpe, gross, best half-life | 0.36 |
| **Sharpe, net of 5 bps/side** | **-0.22** |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 13.0% |
| cost-model cost a year | 2.38% |
| long leg / short leg excess return a year | 0.59% / 0.59% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.31 | 0.03 | -0.14 | -0.05 | 0.13 | -0.54 | -0.39 | -0.20 | -0.16 | 0.18 | 0.26 | 0.18 | 0.23 | -0.10 | 0.55 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.51 | -0.62 | -8.89% | 7.08% | 56.2% |
| 2 | -1.34 | 0.32 | -3.51% | 4.09% | 32.4% |
| 5 | -0.54 | 0.62 | -1.48% | 2.93% | 23.3% |
| 10 | -0.24 | 0.60 | -0.70% | 2.20% | 17.5% |
| 20 | -0.22 | 0.36 | -0.71% | 1.64% | 13.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.15 | 0.15 | 0.26 | 0.26 | 0.20 | 0.15 | 0.18 | 0.09 | 0.08 | 0.02 | -0.15 | -0.09 | -0.13 | -0.17 | 0.04 | 0.15 | 0.04 | -0.10 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.17 | 2.21 | 1.58 |
| 2013 | 0.72 | 0.67 | -0.02 |
| 2014 | 0.43 | -1.20 | -1.74 |
| 2015 | 0.61 | -1.28 | -1.75 |
| 2016 | 0.05 | 1.95 | 1.35 |
| 2017 | 0.60 | 0.49 | -0.17 |
| 2018 | 0.29 | -0.44 | -1.00 |
| 2019 | -0.39 | 1.09 | 0.52 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.22 | 0.59 |
