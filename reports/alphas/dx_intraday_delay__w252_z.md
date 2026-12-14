# dx_intraday_delay__w252_z

Price delay of 5-minute returns to SPY (lag-1 and lag-2 response share) over W sessions; long delayed stocks (Hou & Moskowitz 2005) [W=252, z].

Family D, catalogue idea K18; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 2.07 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, best half-life | 0.33 |
| **Sharpe, net of 5 bps/side** | **0.08** |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.36% |
| long leg / short leg excess return a year | 0.37% / 0.29% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.05 | -0.02 | -0.01 | 0.11 | 0.04 | 0.46 | 0.01 | 0.49 | 0.02 | -0.21 | -0.26 | -0.18 | -0.24 | 0.18 | 0.43 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.24 | -0.40% | 0.65% | 5.2% |
| 2 | 0.01 | 0.31 | 0.01% | 0.38% | 3.0% |
| 5 | 0.05 | 0.32 | 0.10% | 0.32% | 2.5% |
| 10 | 0.07 | 0.32 | 0.13% | 0.28% | 2.3% |
| 20 | 0.08 | 0.33 | 0.15% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.24 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 | 0.25 | 0.25 | 0.27 | 0.28 | 0.28 | 0.27 | 0.28 | 0.27 | 0.26 | 0.26 | 0.26 | 0.25 | 0.23 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.30 | 0.74 | 0.47 |
| 2013 | 0.11 | 0.52 | 0.28 |
| 2014 | -0.27 | -1.12 | -1.44 |
| 2015 | 0.28 | -0.13 | -0.40 |
| 2016 | -0.33 | -1.49 | -1.68 |
| 2017 | 0.63 | 2.68 | 2.37 |
| 2018 | 0.27 | 0.99 | 0.70 |
| 2019 | 0.82 | 1.41 | 1.18 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.33 | -0.04 |
