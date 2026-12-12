# rx_event_eps_combo2_42

TNIC-3 and SIC peers (top 10 each): average of the two graphs' mean peer EPS surprise over price in the last 42 sessions (propagate peers' earnings surprises).

Family B, catalogue idea B13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.25 |
| IC t-stat (Newey-West, 10 lags) | 3.81 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, best half-life | 0.29 |
| **Sharpe, net of 5 bps/side** | **-0.23** |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 5.5% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year | 0.15% / 0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | -0.01 | -0.04 | 0.03 | 0.04 | 0.04 | 0.07 | 0.05 | -0.02 | -0.02 | -0.02 | -0.03 | -0.06 | -0.01 | 0.02 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.26 | 0.11 | -2.28% | 2.23% | 17.7% |
| 2 | -0.56 | 0.29 | -1.02% | 1.30% | 10.3% |
| 5 | -0.31 | 0.33 | -0.57% | 0.93% | 7.4% |
| 10 | -0.23 | 0.29 | -0.42% | 0.69% | 5.5% |
| 20 | -0.24 | 0.18 | -0.44% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.43 | 0.40 | 0.44 | 0.46 | 0.48 | 0.49 | 0.40 | 0.40 | 0.36 | 0.34 | 0.37 | 0.34 | 0.39 | 0.35 | 0.37 | 0.38 | 0.39 | 0.35 | 0.43 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.67 | -1.53 | -1.95 |
| 2013 | 0.54 | -0.12 | -0.77 |
| 2014 | 0.68 | 1.64 | 1.13 |
| 2015 | 0.12 | 0.09 | -0.38 |
| 2016 | 0.38 | 0.03 | -0.43 |
| 2017 | 0.42 | 1.50 | 0.90 |
| 2018 | 0.35 | 0.62 | -0.00 |
| 2019 | 0.24 | 0.75 | 0.25 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.33 | 0.47 |
