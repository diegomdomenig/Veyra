# rx_event_ea_own13f_pre

13F common-ownership peers' earnings-announcement returns (last 10 sessions) for names expected to announce within ~10 sessions (propagate before own release).

Family B, catalogue idea B13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0069 |
| IC information ratio, annualised | 1.39 |
| IC t-stat (Newey-West, 10 lags) | 2.73 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, best half-life | 0.67 |
| **Sharpe, net of 5 bps/side** | **-0.27** |
| Sharpe, net, traded one session later | -0.87 |
| Sharpe, net of the cost model ($100M) | -4.61 |
| annual return, net of 5 bps | -2.48% |
| daily turnover | 67.8% |
| cost-model cost a year | 51.60% |
| long leg / short leg excess return a year | 3.60% / 2.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 12% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | 0.02 | 0.01 | 0.05 | 0.03 | 0.03 | 0.05 | 0.04 | -0.02 | -0.01 | -0.00 | -0.05 | 0.00 | 0.05 | 0.01 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.67 | -2.48% | 8.54% | 67.8% |
| 2 | -0.31 | 0.43 | -0.38% | 0.67% | 5.3% |
| 5 | -0.40 | 0.22 | -0.50% | 0.52% | 4.1% |
| 10 | -0.48 | 0.07 | -0.61% | 0.45% | 3.6% |
| 20 | -0.50 | -0.02 | -0.67% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.69 | 0.55 | 0.35 | 0.36 | 0.00 | 0.25 | 0.06 | 0.16 | -0.15 | -0.55 | -0.56 | -0.30 | -0.32 | -0.44 | -0.21 | -0.47 | -0.44 | -0.42 | -0.26 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.21 | -1.22 | -2.25 |
| 2013 | -0.27 | 0.81 | -0.15 |
| 2014 | 1.24 | 1.67 | 0.17 |
| 2015 | -0.38 | 0.87 | -0.30 |
| 2016 | 1.09 | 2.00 | 1.18 |
| 2017 | 1.35 | 0.87 | 0.32 |
| 2018 | 0.69 | 0.81 | -0.37 |
| 2019 | 0.60 | -0.81 | -2.00 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.53 | 0.54 |
