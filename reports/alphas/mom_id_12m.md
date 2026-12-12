# mom_id_12m

12-1 month sum of intraday returns.

Family C, catalogue idea C16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0083 |
| IC information ratio, annualised | 1.46 |
| IC t-stat (Newey-West, 10 lags) | 4.09 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, best half-life | 0.67 |
| **Sharpe, net of 5 bps/side** | **0.46** |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.41 |
| annual return, net of 5 bps | 1.43% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year | 1.27% / 0.80% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.12 | 0.07 | 0.04 | 0.03 | -0.03 | 0.86 | 0.04 | 0.28 | 0.12 | -0.26 | -0.26 | -0.20 | -0.25 | 0.11 | 0.81 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.31 | 0.77 | 0.95% | 1.16% | 9.2% |
| 2 | 0.45 | 0.71 | 1.39% | 0.56% | 4.5% |
| 5 | 0.46 | 0.67 | 1.43% | 0.42% | 3.3% |
| 10 | 0.45 | 0.65 | 1.42% | 0.35% | 2.8% |
| 20 | 0.42 | 0.60 | 1.33% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.83 | 0.79 | 0.75 | 0.76 | 0.77 | 0.77 | 0.77 | 0.78 | 0.76 | 0.74 | 0.73 | 0.73 | 0.74 | 0.73 | 0.72 | 0.72 | 0.73 | 0.73 | 0.72 | 0.72 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.04 | 0.91 | 0.68 |
| 2013 | 0.85 | 1.90 | 1.61 |
| 2014 | 0.48 | 0.19 | -0.12 |
| 2015 | 1.75 | 1.52 | 1.34 |
| 2016 | -0.21 | -0.29 | -0.52 |
| 2017 | 0.69 | 1.05 | 0.79 |
| 2018 | 1.43 | 0.44 | 0.25 |
| 2019 | 0.66 | 0.09 | -0.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.81 | 1.00 | 0.73 |
