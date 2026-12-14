# dx_abtone_pr

Abnormal release tone: minus the residual of the EX-99 earnings release's LM tone on ranks of SUE, revenue growth, the 63-session return and a loss dummy; held h sessions [h=63, rank].

Family D, catalogue idea TX5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -1.33 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.39 |
| Sharpe, gross, best half-life | -0.16 |
| **Sharpe, net of 5 bps/side** | **-0.55** |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.35% |
| long leg / short leg excess return a year | 0.32% / -0.54% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 73% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.07 | -0.10 | 0.01 | -0.04 | -0.01 | -0.24 | -0.05 | -0.24 | 0.07 | 0.08 | 0.27 | 0.20 | 0.35 | -0.07 | 0.21 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.19 | -0.39 | -1.53% | 0.79% | 6.2% |
| 2 | -0.73 | -0.25 | -0.94% | 0.37% | 2.9% |
| 5 | -0.67 | -0.24 | -0.88% | 0.32% | 2.5% |
| 10 | -0.62 | -0.21 | -0.82% | 0.29% | 2.3% |
| 20 | -0.55 | -0.16 | -0.73% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.09 | -0.08 | -0.05 | -0.06 | -0.06 | -0.09 | -0.08 | -0.07 | -0.06 | -0.04 | -0.06 | -0.07 | -0.06 | -0.06 | -0.06 | -0.08 | -0.08 | -0.06 | -0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.34 | 0.73 | 0.32 |
| 2013 | 0.17 | 0.08 | -0.34 |
| 2014 | 0.18 | 0.68 | 0.21 |
| 2015 | -0.57 | -1.38 | -1.71 |
| 2016 | 0.04 | 1.77 | 1.43 |
| 2017 | -0.66 | -1.99 | -2.41 |
| 2018 | -0.39 | -1.79 | -2.21 |
| 2019 | 0.00 | 0.29 | -0.08 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.14 | -0.11 |
