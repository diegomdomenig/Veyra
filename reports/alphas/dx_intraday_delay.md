# dx_intraday_delay

Price delay of 5-minute returns to SPY (lag-1 and lag-2 response share) over W sessions; long delayed stocks (Hou & Moskowitz 2005) [W=126, rank].

Family D, catalogue idea K18; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 2.96 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, best half-life | 0.52 |
| **Sharpe, net of 5 bps/side** | **0.19** |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year | 0.56% / 0.39% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 97% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.01 | -0.02 | -0.02 | 0.09 | -0.02 | 0.44 | 0.00 | 0.42 | 0.02 | -0.17 | -0.27 | -0.14 | -0.20 | 0.14 | 0.36 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.48 | -0.39% | 1.03% | 8.2% |
| 2 | 0.12 | 0.54 | 0.22% | 0.53% | 4.2% |
| 5 | 0.18 | 0.54 | 0.34% | 0.41% | 3.3% |
| 10 | 0.19 | 0.52 | 0.36% | 0.35% | 2.8% |
| 20 | 0.18 | 0.48 | 0.33% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.35 | 0.34 | 0.34 | 0.32 | 0.32 | 0.32 | 0.33 | 0.33 | 0.34 | 0.36 | 0.34 | 0.33 | 0.34 | 0.32 | 0.32 | 0.32 | 0.30 | 0.28 | 0.27 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.75 | 1.35 | 1.01 |
| 2013 | 0.00 | 0.30 | -0.01 |
| 2014 | -0.17 | -0.93 | -1.39 |
| 2015 | 0.42 | 0.57 | 0.25 |
| 2016 | -0.31 | -1.27 | -1.50 |
| 2017 | 0.70 | 3.02 | 2.57 |
| 2018 | 0.44 | 0.96 | 0.63 |
| 2019 | 0.75 | 1.59 | 1.24 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.48 | 0.08 |
