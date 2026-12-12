# rx_event_ea_sicall_fade5

All same-SIC2 peers (weighted by shared digits): minus the mean earnings-announcement return of peers that announced in the last 5 sessions (fade the read-through, 1-5 days).

Family B, catalogue idea B13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.46 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, best half-life | 0.25 |
| **Sharpe, net of 5 bps/side** | **-0.41** |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.72% |
| daily turnover | 7.2% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year | 0.70% / -0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 54% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.08 | 0.06 | -0.01 | 0.05 | -0.00 | 0.28 | 0.04 | 0.08 | 0.03 | -0.16 | -0.15 | -0.04 | -0.14 | 0.11 | 0.11 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.96 | 0.07 | -10.69% | 10.69% | 84.8% |
| 2 | -1.53 | 0.05 | -3.19% | 3.03% | 24.1% |
| 5 | -1.03 | 0.13 | -1.87% | 1.85% | 14.7% |
| 10 | -0.64 | 0.23 | -1.11% | 1.27% | 10.1% |
| 20 | -0.41 | 0.25 | -0.72% | 0.91% | 7.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | -0.04 | 0.31 | 0.36 | 0.20 | -0.13 | -0.03 | 0.14 | -0.16 | -0.06 | -0.01 | 0.14 | 0.14 | 0.08 | -0.16 | -0.04 | 0.03 | 0.05 | 0.16 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.25 | -0.27 | -0.91 |
| 2013 | 0.05 | 0.67 | -0.06 |
| 2014 | 0.26 | -0.64 | -1.40 |
| 2015 | -0.03 | 1.54 | 0.90 |
| 2016 | -0.22 | 0.04 | -0.60 |
| 2017 | -0.02 | 0.49 | -0.30 |
| 2018 | -0.33 | 0.00 | -0.69 |
| 2019 | 0.74 | 0.15 | -0.38 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.46 | 0.07 | 0.28 |
