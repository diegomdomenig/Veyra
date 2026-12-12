# rx_comp_earn_21d

Named-competitor graph (10-K): mean over i's competitors of their residual returns on 8-K earnings-release sessions in the last 21 sessions (earnings contagion).

Family B, catalogue idea B13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.37 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, best half-life | 0.02 |
| **Sharpe, net of 5 bps/side** | **-0.51** |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.92% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year | 1.51% / -1.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 44% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | -0.03 | 0.04 | 0.00 | -0.07 | 0.01 | 0.03 | -0.09 | 0.05 | 0.00 | -0.02 | 0.06 | -0.03 | -0.03 | 0.02 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.28 | 0.14 | -2.65% | 2.70% | 21.4% |
| 2 | -1.04 | -0.09 | -1.88% | 1.46% | 11.6% |
| 5 | -0.82 | -0.03 | -1.45% | 1.15% | 9.1% |
| 10 | -0.63 | 0.02 | -1.13% | 0.91% | 7.2% |
| 20 | -0.51 | 0.02 | -0.92% | 0.71% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.06 | 0.13 | 0.13 | 0.09 | 0.02 | 0.08 | 0.10 | -0.00 | -0.09 | -0.07 | -0.06 | -0.05 | -0.03 | -0.04 | 0.03 | 0.04 | 0.02 | 0.07 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.23 | -0.63 | -1.13 |
| 2013 | 0.59 | -1.66 | -2.29 |
| 2014 | -0.16 | -0.31 | -0.84 |
| 2015 | 0.10 | 0.40 | -0.13 |
| 2016 | 0.09 | 1.26 | 0.77 |
| 2017 | 0.52 | 1.79 | 1.21 |
| 2018 | 0.32 | -0.55 | -1.06 |
| 2019 | -0.00 | -0.25 | -0.77 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.20 | 0.00 |
