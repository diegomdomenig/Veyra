# rev_ind_hedged_21d.vol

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
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, best half-life | 0.15 |
| **Sharpe, net of 5 bps/side** | **-0.44** |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.80% |
| daily turnover | 6.6% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year | 0.35% / -0.08% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.05 | -0.01 | 0.05 | -0.02 | -0.05 | 0.07 | 0.04 | -0.06 | -0.00 | -0.01 | -0.01 | 0.05 | 0.00 | 0.03 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.75 | 0.58 | -3.06% | 3.84% | 30.4% |
| 2 | -0.69 | 0.47 | -1.20% | 1.77% | 14.0% |
| 5 | -0.56 | 0.32 | -0.99% | 1.30% | 10.3% |
| 10 | -0.52 | 0.20 | -0.94% | 1.04% | 8.3% |
| 20 | -0.44 | 0.15 | -0.80% | 0.83% | 6.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.04 | -0.03 | -0.15 | -0.13 | -0.07 | -0.05 | -0.01 | -0.05 | -0.10 | -0.11 | -0.13 | -0.11 | -0.13 | -0.13 | -0.13 | -0.14 | -0.07 | -0.05 | -0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.69 | 0.74 | 0.09 |
| 2013 | 1.04 | 2.42 | 1.71 |
| 2014 | 0.13 | 0.62 | 0.09 |
| 2015 | -1.10 | -2.25 | -2.85 |
| 2016 | -0.13 | 1.31 | 0.78 |
| 2017 | -0.05 | -0.74 | -1.33 |
| 2018 | 0.07 | -0.84 | -1.43 |
| 2019 | -0.18 | 0.19 | -0.40 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.13 | 0.15 |
