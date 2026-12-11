# rev_vwap_5d.vol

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
| Sharpe, gross, unsmoothed | -0.40 |
| Sharpe, gross, best half-life | 0.41 |
| **Sharpe, net of 5 bps/side** | **-0.28** |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 12.9% |
| cost-model cost a year | 1.86% |
| long leg / short leg excess return a year | 0.61% / 0.51% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.30 | 0.01 | -0.14 | -0.03 | 0.13 | -0.55 | -0.37 | -0.21 | -0.15 | 0.18 | 0.25 | 0.19 | 0.22 | -0.09 | 0.53 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.81 | -0.40 | -8.20% | 7.10% | 56.4% |
| 2 | -1.50 | 0.47 | -3.29% | 4.08% | 32.4% |
| 5 | -0.67 | 0.72 | -1.53% | 2.92% | 23.2% |
| 10 | -0.33 | 0.66 | -0.82% | 2.19% | 17.4% |
| 20 | -0.28 | 0.41 | -0.76% | 1.62% | 12.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.15 | 0.15 | 0.26 | 0.26 | 0.20 | 0.15 | 0.18 | 0.09 | 0.08 | 0.02 | -0.15 | -0.09 | -0.13 | -0.17 | 0.04 | 0.15 | 0.04 | -0.10 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.17 | 2.00 | 1.27 |
| 2013 | 0.72 | 1.02 | 0.15 |
| 2014 | 0.43 | -0.99 | -1.65 |
| 2015 | 0.61 | -1.42 | -1.99 |
| 2016 | 0.05 | 2.04 | 1.31 |
| 2017 | 0.60 | 0.18 | -0.58 |
| 2018 | 0.29 | -0.34 | -0.96 |
| 2019 | -0.39 | 1.33 | 0.70 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.22 | 0.59 |
