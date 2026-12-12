# rx_event_ea_own13f_pre

13F common-ownership peers' earnings-announcement returns (last 10 sessions) for names expected to announce within ~10 sessions (propagate before own release).

Family B, catalogue idea B13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0073 |
| IC information ratio, annualised | 1.46 |
| IC t-stat (Newey-West, 10 lags) | 2.57 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, best half-life | 0.67 |
| **Sharpe, net of 5 bps/side** | **0.13** |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 4.6% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year | 0.21% / 0.75% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 9% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.04 | 0.01 | -0.02 | -0.02 | 0.02 | 0.03 | 0.04 | 0.00 | -0.01 | -0.01 | -0.05 | -0.08 | -0.05 | 0.05 | 0.01 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.78 | -0.49% | 6.89% | 54.7% |
| 2 | 0.13 | 0.67 | 0.18% | 0.58% | 4.6% |
| 5 | 0.02 | 0.48 | 0.02% | 0.46% | 3.7% |
| 10 | -0.10 | 0.31 | -0.15% | 0.41% | 3.2% |
| 20 | -0.20 | 0.19 | -0.29% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.73 | 0.71 | 0.52 | 0.33 | -0.02 | 0.10 | -0.15 | -0.18 | -0.49 | -0.73 | -0.80 | -0.40 | -0.39 | -0.56 | -0.17 | -0.39 | -0.58 | -0.41 | -0.24 | -0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | 0.09 | 1.79 | 1.55 |
| 2014 | 1.24 | 0.64 | -0.15 |
| 2015 | -0.38 | -0.25 | -0.99 |
| 2016 | 1.09 | 1.03 | 0.37 |
| 2017 | 1.33 | -0.05 | -0.86 |
| 2018 | 0.69 | 1.28 | 0.53 |
| 2019 | 0.60 | -0.45 | -1.19 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.31 | 0.65 |
