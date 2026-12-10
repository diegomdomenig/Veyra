# rev_ind_hedged_21d.barra

Within-industry 1-month reversal plus 1-month industry momentum (lambda = 1).

Family A, catalogue idea A2; neutralisation: market+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.04 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, best half-life | 0.47 |
| **Sharpe, net of 5 bps/side** | **-0.12** |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 8.2% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year | 0.38% / 0.62% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.08 | 0.00 | -0.02 | 0.03 | 0.18 | 0.10 | 0.13 | -0.06 | -0.04 | 0.05 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.63 | 0.53 | -3.23% | 4.03% | 32.0% |
| 2 | -0.53 | 0.56 | -1.03% | 1.88% | 14.9% |
| 5 | -0.36 | 0.48 | -0.72% | 1.42% | 11.2% |
| 10 | -0.27 | 0.44 | -0.55% | 1.19% | 9.4% |
| 20 | -0.12 | 0.47 | -0.27% | 1.03% | 8.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.04 | -0.01 | -0.12 | -0.11 | -0.05 | -0.02 | 0.01 | -0.06 | -0.11 | -0.07 | -0.07 | -0.07 | -0.09 | -0.09 | -0.12 | -0.15 | -0.08 | -0.07 | -0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.66 | 1.13 | 0.51 |
| 2013 | 0.88 | 2.98 | 2.27 |
| 2014 | -0.11 | 1.36 | 0.83 |
| 2015 | -1.28 | -1.40 | -2.00 |
| 2016 | 0.14 | 1.22 | 0.68 |
| 2017 | -0.10 | -0.79 | -1.39 |
| 2018 | -0.09 | -1.02 | -1.64 |
| 2019 | -0.16 | 0.57 | -0.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.20 | 0.04 |
