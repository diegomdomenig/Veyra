# trade_size.vol

Change in dollars per trade, 5-session over 252-session (falling = retail inflow).

Family G, catalogue idea G11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.24 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, best half-life | 0.22 |
| **Sharpe, net of 5 bps/side** | **-0.05** |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 4.4% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year | 0.68% / 0.05% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.23 | 0.12 | 0.05 | 0.02 | -0.00 | 0.86 | 0.07 | 0.31 | 0.19 | -0.27 | -0.28 | -0.26 | -0.27 | 0.15 | 0.86 | -0.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.48 | 0.07 | -3.53% | 3.46% | 27.5% |
| 2 | -0.77 | 0.02 | -1.99% | 1.79% | 14.2% |
| 5 | -0.41 | 0.09 | -1.12% | 1.12% | 8.9% |
| 10 | -0.19 | 0.16 | -0.56% | 0.77% | 6.1% |
| 20 | -0.05 | 0.22 | -0.14% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.33 | 0.38 | 0.41 | 0.43 | 0.48 | 0.54 | 0.58 | 0.58 | 0.61 | 0.64 | 0.65 | 0.65 | 0.66 | 0.65 | 0.63 | 0.61 | 0.66 | 0.70 | 0.70 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.43 | -0.27 | -0.54 |
| 2013 | 1.00 | 0.61 | 0.25 |
| 2014 | 0.51 | 1.65 | 1.26 |
| 2015 | 1.76 | 1.59 | 1.38 |
| 2016 | -1.04 | -1.85 | -2.13 |
| 2017 | 0.30 | 0.32 | -0.02 |
| 2018 | 0.73 | 0.77 | 0.52 |
| 2019 | -0.01 | -0.54 | -0.75 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.68 | 0.40 |
