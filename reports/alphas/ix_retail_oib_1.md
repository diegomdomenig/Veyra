# ix_retail_oib_1

Retail (BJZZ sub-penny TRF) share imbalance, 1-session mean of the daily imbalance, whole session.

Family J, catalogue idea J13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 2.35 |
| IC t-stat (Newey-West, 10 lags) | 6.28 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.78 |
| Sharpe, gross, best half-life | 0.94 |
| **Sharpe, net of 5 bps/side** | **-0.82** |
| Sharpe, net, traded one session later | -1.07 |
| Sharpe, net of the cost model ($100M) | -1.36 |
| annual return, net of 5 bps | -1.04% |
| daily turnover | 15.7% |
| cost-model cost a year | 2.66% |
| long leg / short leg excess return a year | 0.40% / 0.72% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.23 | 0.06 | -0.08 | -0.05 | 0.15 | -0.02 | -0.11 | -0.03 | -0.03 | 0.04 | 0.06 | 0.01 | 0.05 | 0.00 | 0.12 | -1.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -13.12 | 1.78 | -13.83% | 15.46% | 122.7% |
| 2 | -5.03 | 1.93 | -5.94% | 7.96% | 63.2% |
| 5 | -2.47 | 1.65 | -3.02% | 4.78% | 38.0% |
| 10 | -1.36 | 1.32 | -1.70% | 3.10% | 24.6% |
| 20 | -0.82 | 0.94 | -1.04% | 1.98% | 15.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.21 | 0.13 | 0.22 | 0.26 | 0.15 | 0.08 | 0.14 | 0.09 | 0.10 | 0.09 | 0.16 | 0.15 | 0.11 | 0.18 | 0.08 | 0.13 | 0.10 | 0.21 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.89 | 2.27 | 0.73 |
| 2013 | 1.11 | 1.85 | 0.14 |
| 2014 | 0.39 | -0.93 | -2.66 |
| 2015 | 0.47 | 0.96 | -0.61 |
| 2016 | 0.41 | 1.11 | -0.52 |
| 2017 | 0.33 | 1.11 | -0.83 |
| 2018 | -0.15 | 0.26 | -1.72 |
| 2019 | 0.19 | 0.81 | -1.25 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.53 | 0.50 |
