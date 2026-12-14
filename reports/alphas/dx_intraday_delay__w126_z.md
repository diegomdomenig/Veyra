# dx_intraday_delay__w126_z

Price delay of 5-minute returns to SPY (lag-1 and lag-2 response share) over W sessions; long delayed stocks (Hou & Moskowitz 2005) [W=126, z].

Family D, catalogue idea K18; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.89 |
| IC t-stat (Newey-West, 10 lags) | 2.65 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, best half-life | 0.47 |
| **Sharpe, net of 5 bps/side** | **0.15** |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.54% |
| long leg / short leg excess return a year | 0.51% / 0.46% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 97% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.01 | -0.03 | -0.03 | 0.10 | 0.00 | 0.43 | 0.03 | 0.40 | 0.01 | -0.16 | -0.27 | -0.14 | -0.21 | 0.14 | 0.34 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.41 | -0.40% | 1.02% | 8.1% |
| 2 | 0.11 | 0.48 | 0.22% | 0.53% | 4.2% |
| 5 | 0.15 | 0.47 | 0.31% | 0.41% | 3.3% |
| 10 | 0.15 | 0.44 | 0.30% | 0.36% | 2.8% |
| 20 | 0.13 | 0.41 | 0.27% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.31 | 0.30 | 0.29 | 0.28 | 0.28 | 0.27 | 0.29 | 0.29 | 0.30 | 0.31 | 0.30 | 0.28 | 0.28 | 0.27 | 0.26 | 0.26 | 0.25 | 0.22 | 0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.72 | 1.25 | 0.89 |
| 2013 | -0.01 | 0.30 | 0.03 |
| 2014 | -0.16 | -0.54 | -0.99 |
| 2015 | 0.33 | 0.35 | 0.03 |
| 2016 | -0.33 | -1.54 | -1.77 |
| 2017 | 0.64 | 2.70 | 2.27 |
| 2018 | 0.42 | 1.49 | 1.13 |
| 2019 | 0.63 | 1.25 | 0.92 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.42 | 0.01 |
