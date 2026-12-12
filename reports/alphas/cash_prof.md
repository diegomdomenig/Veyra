# cash_prof

Cash-based operating profitability: TTM operating cash flow plus R&D over assets a year earlier.

Family D, catalogue idea D4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0077 |
| IC information ratio, annualised | 2.04 |
| IC t-stat (Newey-West, 10 lags) | 5.67 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, best half-life | 1.07 |
| **Sharpe, net of 5 bps/side** | **0.79** |
| Sharpe, net, traded one session later | 0.71 |
| Sharpe, net of the cost model ($100M) | 0.71 |
| annual return, net of 5 bps | 1.67% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | 1.30% / 0.94% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.12 | 0.02 | 0.04 | 0.05 | 0.12 | 0.33 | 0.11 | 0.24 | -0.03 | -0.17 | -0.49 | 0.15 | -0.47 | 0.21 | 0.45 | 0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.79 | 1.07 | 1.67% | 0.34% | 2.7% |
| 2 | 0.78 | 1.04 | 1.64% | 0.28% | 2.2% |
| 5 | 0.76 | 1.01 | 1.59% | 0.27% | 2.1% |
| 10 | 0.74 | 0.99 | 1.55% | 0.26% | 2.0% |
| 20 | 0.72 | 0.96 | 1.50% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.77 | 0.75 | 0.73 | 0.72 | 0.72 | 0.72 | 0.72 | 0.72 | 0.71 | 0.70 | 0.69 | 0.68 | 0.67 | 0.66 | 0.65 | 0.66 | 0.66 | 0.66 | 0.66 | 0.65 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.21 | -0.63 | -0.94 |
| 2013 | -0.14 | -0.43 | -0.76 |
| 2014 | 1.25 | 3.01 | 2.69 |
| 2015 | 0.83 | 1.71 | 1.42 |
| 2016 | 0.45 | 0.70 | 0.45 |
| 2017 | 1.54 | 2.01 | 1.73 |
| 2018 | 1.82 | 2.53 | 2.30 |
| 2019 | 0.23 | -0.31 | -0.56 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.87 | 0.52 | 0.95 |
