# rev_ind_hedged_21d

Within-industry 1-month reversal plus 1-month industry momentum (lambda = 1).

Family A, catalogue idea A2; neutralisation: market+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.39 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, best half-life | 0.36 |
| **Sharpe, net of 5 bps/side** | **-0.11** |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 6.4% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year | 0.38% / 0.41% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | -0.05 | -0.01 | 0.07 | 0.01 | -0.02 | 0.07 | 0.08 | -0.10 | 0.00 | -0.03 | -0.05 | 0.03 | 0.02 | 0.04 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.34 | 0.67 | -2.72% | 3.82% | 30.3% |
| 2 | -0.37 | 0.62 | -0.75% | 1.75% | 13.9% |
| 5 | -0.26 | 0.47 | -0.54% | 1.27% | 10.1% |
| 10 | -0.21 | 0.38 | -0.45% | 1.02% | 8.1% |
| 20 | -0.11 | 0.36 | -0.26% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.04 | -0.03 | -0.15 | -0.13 | -0.07 | -0.05 | -0.01 | -0.05 | -0.10 | -0.11 | -0.13 | -0.11 | -0.13 | -0.13 | -0.13 | -0.14 | -0.07 | -0.05 | -0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.69 | 1.30 | 0.75 |
| 2013 | 1.04 | 2.72 | 2.12 |
| 2014 | 0.13 | 1.24 | 0.86 |
| 2015 | -1.10 | -1.55 | -2.02 |
| 2016 | -0.13 | 0.91 | 0.49 |
| 2017 | -0.05 | -0.66 | -1.12 |
| 2018 | 0.07 | -1.26 | -1.77 |
| 2019 | -0.18 | 0.54 | 0.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.13 | 0.15 |
