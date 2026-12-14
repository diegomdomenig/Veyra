# ix_retail_oib_1530_1

Retail (BJZZ) share imbalance from trades before 15:30, 1-session mean.

Family J, catalogue idea J13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 2.21 |
| IC t-stat (Newey-West, 10 lags) | 6.00 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.64 |
| Sharpe, gross, best half-life | 0.93 |
| **Sharpe, net of 5 bps/side** | **-0.82** |
| Sharpe, net, traded one session later | -1.03 |
| Sharpe, net of the cost model ($100M) | -1.37 |
| annual return, net of 5 bps | -1.05% |
| daily turnover | 15.8% |
| cost-model cost a year | 2.68% |
| long leg / short leg excess return a year | 0.36% / 0.76% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.25 | 0.09 | -0.12 | -0.05 | 0.17 | -0.05 | -0.12 | -0.05 | -0.06 | 0.04 | 0.08 | -0.02 | 0.06 | 0.00 | 0.14 | -1.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -13.33 | 1.64 | -14.02% | 15.49% | 122.9% |
| 2 | -5.00 | 1.92 | -5.96% | 8.00% | 63.5% |
| 5 | -2.39 | 1.68 | -2.97% | 4.80% | 38.1% |
| 10 | -1.32 | 1.34 | -1.67% | 3.11% | 24.7% |
| 20 | -0.82 | 0.93 | -1.05% | 1.99% | 15.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.25 | 0.14 | 0.23 | 0.25 | 0.14 | 0.05 | 0.16 | 0.08 | 0.09 | 0.09 | 0.16 | 0.17 | 0.15 | 0.18 | 0.05 | 0.13 | 0.11 | 0.18 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.89 | 2.61 | 1.10 |
| 2013 | 0.96 | 1.77 | 0.10 |
| 2014 | 0.49 | -0.85 | -2.54 |
| 2015 | 0.46 | 1.08 | -0.49 |
| 2016 | 0.44 | 1.06 | -0.56 |
| 2017 | 0.24 | 0.69 | -1.27 |
| 2018 | -0.16 | 0.58 | -1.42 |
| 2019 | 0.08 | 0.40 | -1.64 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.52 | 0.48 |
