# dx_fomc_cycle_xs

FOMC cycle: long speculative (63-session volatility) names in even weeks since the last FOMC meeting, short them in odd weeks (industry-neutral only: the bet is the volatility factor's timing) [w=63, rank].

Family D, catalogue idea R6; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.33 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, best half-life | 0.23 |
| **Sharpe, net of 5 bps/side** | **-0.81** |
| Sharpe, net, traded one session later | -1.32 |
| Sharpe, net of the cost model ($100M) | -1.99 |
| annual return, net of 5 bps | -4.44% |
| daily turnover | 43.3% |
| cost-model cost a year | 12.16% |
| long leg / short leg excess return a year | 1.00% / 0.26% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.03 | 0.01 | 0.01 | 0.01 | -0.02 | -0.00 | 0.02 | -0.05 | 0.03 | 0.00 | 0.03 | 0.05 | 0.02 | 0.00 | 0.01 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | 0.23 | -4.44% | 5.46% | 43.3% |
| 2 | -1.36 | -0.26 | -7.31% | 5.64% | 44.8% |
| 5 | -1.49 | -0.19 | -7.73% | 6.48% | 51.4% |
| 10 | -1.70 | -0.49 | -8.77% | 6.02% | 47.8% |
| 20 | -1.68 | -0.61 | -8.42% | 5.13% | 40.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | -0.46 | -0.42 | -0.23 | -0.34 | -0.36 | 0.06 | 0.30 | -0.27 | -0.07 | 0.11 | -0.23 | -0.24 | -0.09 | 0.12 | -0.29 | -0.15 | 0.14 | -0.47 | -0.41 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.07 | 0.79 | -0.26 |
| 2013 | -0.91 | -0.84 | -2.24 |
| 2014 | 0.32 | 0.74 | -0.26 |
| 2015 | 1.51 | 2.12 | 1.06 |
| 2016 | 1.16 | 0.85 | 0.08 |
| 2017 | -0.84 | -1.13 | -2.63 |
| 2018 | -0.79 | -1.24 | -2.26 |
| 2019 | -0.57 | -0.32 | -1.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.29 | -0.07 |
