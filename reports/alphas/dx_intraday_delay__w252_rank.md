# dx_intraday_delay__w252_rank

Price delay of 5-minute returns to SPY (lag-1 and lag-2 response share) over W sessions; long delayed stocks (Hou & Moskowitz 2005) [W=252, rank].

Family D, catalogue idea K18; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.43 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, best half-life | 0.39 |
| **Sharpe, net of 5 bps/side** | **0.11** |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.34% |
| long leg / short leg excess return a year | 0.38% / 0.33% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 93% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.05 | -0.02 | 0.00 | 0.10 | 0.02 | 0.47 | 0.00 | 0.50 | 0.03 | -0.21 | -0.26 | -0.17 | -0.22 | 0.18 | 0.43 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.28 | -0.38% | 0.67% | 5.3% |
| 2 | 0.00 | 0.33 | 0.00% | 0.38% | 3.0% |
| 5 | 0.06 | 0.36 | 0.12% | 0.31% | 2.5% |
| 10 | 0.09 | 0.37 | 0.18% | 0.28% | 2.2% |
| 20 | 0.11 | 0.39 | 0.21% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.29 | 0.28 | 0.27 | 0.27 | 0.28 | 0.28 | 0.29 | 0.29 | 0.31 | 0.32 | 0.32 | 0.32 | 0.32 | 0.31 | 0.31 | 0.31 | 0.31 | 0.29 | 0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.31 | 0.76 | 0.47 |
| 2013 | 0.13 | 0.37 | 0.10 |
| 2014 | -0.31 | -1.09 | -1.44 |
| 2015 | 0.33 | 0.06 | -0.22 |
| 2016 | -0.25 | -1.25 | -1.45 |
| 2017 | 0.80 | 2.70 | 2.37 |
| 2018 | 0.26 | 0.75 | 0.45 |
| 2019 | 0.93 | 1.54 | 1.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.39 | 0.05 |
