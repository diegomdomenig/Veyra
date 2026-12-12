# rx_event_ea_sic_fade

SIC peers (top 10): minus the mean earnings-announcement return of peers that announced in the last 21 sessions (fade industry earnings read-through).

Family B, catalogue idea B13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.44 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, best half-life | -0.02 |
| **Sharpe, net of 5 bps/side** | **-0.59** |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 5.3% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year | 0.66% / -0.70% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 69% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.02 | 0.08 | -0.05 | 0.03 | 0.01 | 0.06 | -0.05 | 0.01 | -0.02 | -0.10 | -0.03 | 0.00 | -0.04 | 0.05 | 0.02 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.91 | 0.29 | -3.84% | 4.17% | 33.1% |
| 2 | -1.04 | 0.09 | -1.71% | 1.61% | 12.8% |
| 5 | -0.75 | 0.11 | -1.20% | 1.14% | 9.0% |
| 10 | -0.61 | 0.08 | -0.98% | 0.87% | 6.9% |
| 20 | -0.59 | -0.02 | -0.96% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.16 | 0.15 | 0.03 | 0.05 | -0.06 | -0.06 | 0.00 | 0.01 | 0.09 | 0.08 | 0.13 | 0.01 | -0.03 | 0.01 | -0.03 | -0.11 | -0.05 | 0.02 | -0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.24 | 0.04 | -0.51 |
| 2013 | 0.35 | -0.30 | -0.96 |
| 2014 | -0.23 | -0.74 | -1.36 |
| 2015 | 0.30 | -0.40 | -1.03 |
| 2016 | -0.24 | 0.30 | -0.17 |
| 2017 | 0.51 | 1.08 | 0.46 |
| 2018 | 0.58 | 0.39 | -0.18 |
| 2019 | 0.04 | -0.56 | -1.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.12 | 0.38 |
