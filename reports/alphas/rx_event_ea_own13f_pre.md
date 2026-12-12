# rx_event_ea_own13f_pre

13F common-ownership peers' earnings-announcement returns (last 10 sessions) for names expected to announce within ~10 sessions (propagate before own release).

Family B, catalogue idea B13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0069 |
| IC information ratio, annualised | 1.38 |
| IC t-stat (Newey-West, 10 lags) | 2.72 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, best half-life | 0.45 |
| **Sharpe, net of 5 bps/side** | **-0.29** |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 5.3% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year | 0.35% / 0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 12% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.06 | -0.01 | -0.04 | 0.03 | 0.02 | 0.06 | 0.06 | 0.01 | 0.03 | 0.01 | -0.03 | -0.08 | -0.02 | 0.06 | 0.02 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.56 | -3.69% | 8.53% | 67.7% |
| 2 | -0.29 | 0.45 | -0.36% | 0.67% | 5.3% |
| 5 | -0.40 | 0.21 | -0.50% | 0.52% | 4.1% |
| 10 | -0.50 | 0.04 | -0.65% | 0.45% | 3.6% |
| 20 | -0.53 | -0.06 | -0.73% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.69 | 0.55 | 0.35 | 0.36 | 0.00 | 0.25 | 0.06 | 0.16 | -0.15 | -0.55 | -0.56 | -0.30 | -0.32 | -0.44 | -0.21 | -0.47 | -0.44 | -0.42 | -0.25 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.21 | 1.35 | 0.65 |
| 2013 | -0.27 | -0.54 | -1.33 |
| 2014 | 1.24 | 1.00 | 0.21 |
| 2015 | -0.38 | -0.21 | -0.95 |
| 2016 | 1.09 | 0.99 | 0.34 |
| 2017 | 1.33 | -0.10 | -0.90 |
| 2018 | 0.69 | 1.41 | 0.66 |
| 2019 | 0.60 | -0.45 | -1.20 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.53 | 0.54 |
