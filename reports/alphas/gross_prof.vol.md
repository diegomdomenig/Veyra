# gross_prof.vol

Gross profitability: TTM revenue minus cost of revenue over assets a year earlier.

Family D, catalogue idea D3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 1.39 |
| IC t-stat (Newey-West, 10 lags) | 3.67 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, best half-life | 0.68 |
| **Sharpe, net of 5 bps/side** | **0.40** |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.38 |
| annual return, net of 5 bps | 0.76% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.33% |
| long leg / short leg excess return a year | 1.57% / -0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 59% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.17 | 0.11 | -0.04 | 0.06 | 0.12 | 0.40 | 0.12 | 0.33 | -0.04 | -0.17 | -0.47 | -0.15 | -0.44 | 0.14 | 0.42 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 0.67 | 0.71% | 0.35% | 2.8% |
| 2 | 0.38 | 0.67 | 0.73% | 0.30% | 2.4% |
| 5 | 0.39 | 0.68 | 0.75% | 0.29% | 2.3% |
| 10 | 0.40 | 0.68 | 0.76% | 0.29% | 2.3% |
| 20 | 0.39 | 0.67 | 0.73% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.60 | 0.61 | 0.60 | 0.59 | 0.60 | 0.60 | 0.61 | 0.60 | 0.60 | 0.59 | 0.58 | 0.58 | 0.57 | 0.56 | 0.57 | 0.56 | 0.58 | 0.57 | 0.57 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.13 | -1.61 | -1.92 |
| 2013 | -0.20 | -0.10 | -0.45 |
| 2014 | 0.84 | 1.12 | 0.81 |
| 2015 | 1.12 | 0.89 | 0.61 |
| 2016 | -0.09 | -0.14 | -0.42 |
| 2017 | 1.01 | 1.44 | 1.11 |
| 2018 | 2.08 | 3.17 | 2.94 |
| 2019 | 0.20 | 0.00 | -0.25 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.71 | 0.37 | 0.76 |
