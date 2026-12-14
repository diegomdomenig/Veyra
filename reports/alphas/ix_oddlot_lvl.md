# ix_oddlot_lvl

21-session mean odd-lot share of continuous volume (from 2014; flat before).

Family J, catalogue idea J16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0072 |
| IC information ratio, annualised | 1.85 |
| IC t-stat (Newey-West, 10 lags) | 4.78 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, best half-life | 0.37 |
| **Sharpe, net of 5 bps/side** | **0.04** |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.53% |
| long leg / short leg excess return a year | 0.22% / 0.41% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.10 | -0.01 | 0.12 | 0.04 | -0.08 | 0.52 | 0.09 | 0.45 | 0.05 | -0.22 | -0.34 | -0.17 | -0.35 | 0.12 | 0.50 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.37 | 0.06% | 0.41% | 3.3% |
| 2 | -0.58 | -0.47 | -3.80% | 0.47% | 3.7% |
| 5 | -0.67 | -0.52 | -2.96% | 0.41% | 3.2% |
| 10 | -0.65 | -0.51 | -2.79% | 0.37% | 2.9% |
| 20 | -0.67 | -0.52 | -2.59% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.72 | 0.71 | 0.69 | 0.68 | 0.70 | 0.71 | 0.73 | 0.71 | 0.70 | 0.67 | 0.68 | 0.68 | 0.69 | 0.66 | 0.67 | 0.66 | 0.62 | 0.62 | 0.59 | 0.58 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 4.28 | -1.67 | -1.77 |
| 2013 | -0.06 | 0.83 | 0.36 |
| 2014 | 0.36 | 0.05 | -0.46 |
| 2015 | 0.95 | 1.39 | 1.07 |
| 2016 | 0.02 | -0.94 | -1.30 |
| 2017 | 1.13 | 1.98 | 1.60 |
| 2018 | 0.75 | 0.60 | 0.24 |
| 2019 | 0.99 | 0.40 | 0.06 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.81 | 0.97 | 0.45 |
