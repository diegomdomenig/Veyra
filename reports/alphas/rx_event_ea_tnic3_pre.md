# rx_event_ea_tnic3_pre

TNIC-3 peers' earnings-announcement returns (last 21 sessions) for names expected to announce within ~10 sessions: propagate peers' news before own release.

Family B, catalogue idea B13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0067 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 2.40 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, best half-life | 0.23 |
| **Sharpe, net of 5 bps/side** | **-0.20** |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year | 0.95% / -0.58% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 10% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.04 | -0.07 | 0.03 | 0.06 | 0.04 | -0.02 | 0.03 | -0.04 | 0.04 | 0.04 | 0.04 | 0.08 | 0.06 | -0.02 | 0.03 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | -0.07 | -9.27% | 8.28% | 65.7% |
| 2 | -0.45 | 0.14 | -0.65% | 0.61% | 4.8% |
| 5 | -0.29 | 0.20 | -0.43% | 0.48% | 3.8% |
| 10 | -0.20 | 0.23 | -0.31% | 0.41% | 3.3% |
| 20 | -0.22 | 0.16 | -0.36% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.67 | 0.51 | 0.63 | 0.19 | -0.26 | 0.12 | 0.11 | 0.01 | -0.01 | 0.18 | -0.38 | -0.26 | -0.22 | -0.09 | -0.01 | 0.24 | 0.50 | 0.35 | 0.31 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.16 | -0.83 | -1.24 |
| 2013 | 1.52 | 0.26 | -0.18 |
| 2014 | 0.71 | 0.75 | 0.31 |
| 2015 | -0.93 | 0.81 | 0.34 |
| 2016 | 1.61 | 0.51 | 0.13 |
| 2017 | 0.69 | 1.33 | 0.86 |
| 2018 | 0.46 | -0.82 | -1.25 |
| 2019 | 1.17 | 0.08 | -0.32 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.72 | -0.01 | 0.13 |
