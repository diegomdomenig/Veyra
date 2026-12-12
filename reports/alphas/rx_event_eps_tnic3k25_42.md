# rx_event_eps_tnic3k25_42

TNIC-3 peers (top 25): mean of peers' EPS surprises over price in the last 42 sessions (propagate peers' earnings surprises).

Family B, catalogue idea B13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.18 |
| IC t-stat (Newey-West, 10 lags) | 3.49 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, best half-life | 0.40 |
| **Sharpe, net of 5 bps/side** | **-0.04** |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year | 0.33% / 0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.02 | 0.01 | -0.02 | 0.05 | 0.09 | 0.06 | 0.04 | 0.09 | -0.06 | -0.01 | -0.02 | -0.05 | -0.16 | 0.01 | 0.04 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.04 | 0.24 | -1.77% | 1.92% | 15.2% |
| 2 | -0.52 | 0.31 | -0.88% | 1.17% | 9.2% |
| 5 | -0.25 | 0.40 | -0.43% | 0.85% | 6.8% |
| 10 | -0.11 | 0.42 | -0.19% | 0.65% | 5.1% |
| 20 | -0.04 | 0.40 | -0.07% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.37 | 0.30 | 0.35 | 0.36 | 0.34 | 0.38 | 0.32 | 0.32 | 0.29 | 0.29 | 0.30 | 0.28 | 0.29 | 0.28 | 0.31 | 0.34 | 0.32 | 0.29 | 0.31 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.30 | -1.50 | -1.89 |
| 2013 | 0.42 | -0.32 | -0.90 |
| 2014 | 0.68 | 1.23 | 0.81 |
| 2015 | 0.13 | 0.71 | 0.33 |
| 2016 | 0.39 | -0.76 | -1.16 |
| 2017 | 0.67 | 1.48 | 1.00 |
| 2018 | 0.33 | 1.98 | 1.45 |
| 2019 | 0.10 | 1.26 | 0.76 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.23 | 0.54 |
