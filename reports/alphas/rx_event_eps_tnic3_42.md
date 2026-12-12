# rx_event_eps_tnic3_42

TNIC-3 peers: mean of peers' EPS surprises (vs consensus, over price) in the last 42 sessions (propagate peers' earnings surprises).

Family B, catalogue idea B13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.13 |
| IC t-stat (Newey-West, 10 lags) | 3.40 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, best half-life | 0.31 |
| **Sharpe, net of 5 bps/side** | **-0.24** |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 5.2% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year | 0.18% / 0.33% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | -0.02 | -0.00 | 0.02 | 0.08 | 0.05 | 0.04 | 0.04 | -0.05 | -0.02 | -0.02 | -0.01 | -0.09 | 0.02 | 0.02 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.04 | 0.24 | -1.72% | 1.87% | 14.8% |
| 2 | -0.51 | 0.35 | -0.84% | 1.16% | 9.2% |
| 5 | -0.29 | 0.38 | -0.48% | 0.86% | 6.8% |
| 10 | -0.24 | 0.31 | -0.39% | 0.65% | 5.2% |
| 20 | -0.27 | 0.19 | -0.44% | 0.50% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.32 | 0.28 | 0.36 | 0.35 | 0.34 | 0.37 | 0.33 | 0.35 | 0.34 | 0.30 | 0.30 | 0.29 | 0.26 | 0.25 | 0.28 | 0.32 | 0.29 | 0.28 | 0.31 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.25 | -2.30 | -2.76 |
| 2013 | 0.49 | 0.21 | -0.54 |
| 2014 | 0.56 | 1.45 | 0.85 |
| 2015 | 0.12 | 0.51 | 0.05 |
| 2016 | 0.27 | -0.29 | -0.78 |
| 2017 | 0.69 | 2.11 | 1.47 |
| 2018 | 0.23 | 1.22 | 0.58 |
| 2019 | 0.18 | 0.88 | 0.29 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.18 | 0.57 |
