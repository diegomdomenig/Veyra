# tug_21d.vol

Share of the last 21 sessions with an overnight gain and intraday loss, minus the reverse.

Family A, catalogue idea A6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 2.84 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.16 |
| Sharpe, gross, best half-life | 0.35 |
| **Sharpe, net of 5 bps/side** | **-0.64** |
| Sharpe, net, traded one session later | -0.75 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 7.6% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year | 0.38% / 0.05% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.13 | 0.09 | -0.06 | 0.03 | 0.14 | 0.02 | -0.18 | 0.07 | -0.11 | -0.03 | 0.02 | -0.01 | 0.00 | 0.06 | 0.08 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.98 | 1.16 | -2.35% | 3.48% | 27.6% |
| 2 | -0.79 | 0.79 | -0.95% | 1.64% | 13.0% |
| 5 | -0.65 | 0.55 | -0.78% | 1.20% | 9.5% |
| 10 | -0.64 | 0.35 | -0.78% | 0.96% | 7.6% |
| 20 | -0.69 | 0.12 | -0.85% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.16 | 0.14 | 0.12 | 0.10 | 0.09 | 0.10 | 0.11 | 0.07 | 0.04 | 0.07 | 0.05 | 0.02 | -0.00 | -0.01 | -0.04 | -0.05 | -0.07 | -0.10 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.08 | 0.98 | -0.01 |
| 2013 | 0.56 | 3.22 | 1.97 |
| 2014 | 0.29 | -0.88 | -1.97 |
| 2015 | 0.27 | 0.52 | -0.41 |
| 2016 | -0.00 | -0.35 | -1.24 |
| 2017 | 0.51 | 0.84 | -0.41 |
| 2018 | -0.16 | -1.23 | -2.10 |
| 2019 | 0.73 | 0.62 | -0.25 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.13 | 0.30 |
