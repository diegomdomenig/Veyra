# tug_12m.vol

12-1 month overnight minus intraday return (overnight/intraday tug of war).

Family C, catalogue idea C16,G12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0038 |
| IC information ratio, annualised | -1.16 |
| IC t-stat (Newey-West, 10 lags) | -3.12 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.79 |
| Sharpe, gross, best half-life | -0.65 |
| **Sharpe, net of 5 bps/side** | **-1.03** |
| Sharpe, net, traded one session later | -1.04 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | -1.55% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.37% |
| long leg / short leg excess return a year | -0.03% / -0.88% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.07 | 0.08 | -0.14 | 0.02 | 0.16 | -0.45 | -0.07 | -0.10 | -0.17 | 0.19 | 0.13 | 0.04 | 0.10 | 0.03 | 0.31 | -1.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.60 | -0.79 | -2.43% | 0.98% | 7.8% |
| 2 | -1.25 | -0.75 | -1.92% | 0.52% | 4.2% |
| 5 | -1.15 | -0.71 | -1.75% | 0.41% | 3.3% |
| 10 | -1.09 | -0.69 | -1.66% | 0.36% | 2.9% |
| 20 | -1.03 | -0.65 | -1.55% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.38 | -0.36 | -0.34 | -0.35 | -0.36 | -0.37 | -0.37 | -0.38 | -0.38 | -0.36 | -0.36 | -0.35 | -0.36 | -0.37 | -0.36 | -0.38 | -0.38 | -0.39 | -0.38 | -0.39 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.71 | -1.02 | -1.37 |
| 2013 | -0.43 | -1.69 | -2.12 |
| 2014 | 0.14 | 0.48 | 0.03 |
| 2015 | -0.31 | -1.05 | -1.51 |
| 2016 | -0.08 | -1.29 | -1.68 |
| 2017 | -0.03 | -0.27 | -0.80 |
| 2018 | -0.84 | -0.42 | -0.76 |
| 2019 | -0.78 | -0.14 | -0.41 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.48 | -0.48 | -0.19 |
