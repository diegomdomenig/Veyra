# dx_fomc_cycle_xs__w126_z

FOMC cycle: long speculative (126-session volatility) names in even weeks since the last FOMC meeting, short them in odd weeks (industry-neutral only: the bet is the volatility factor's timing) [w=126, z].

Family D, catalogue idea R6; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.20 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, best half-life | 0.20 |
| **Sharpe, net of 5 bps/side** | **-0.64** |
| Sharpe, net, traded one session later | -1.13 |
| Sharpe, net of the cost model ($100M) | -2.16 |
| annual return, net of 5 bps | -4.21% |
| daily turnover | 41.8% |
| cost-model cost a year | 15.70% |
| long leg / short leg excess return a year | 0.55% / 0.78% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.03 | 0.01 | 0.01 | -0.00 | -0.01 | 0.00 | 0.02 | -0.05 | 0.03 | -0.00 | 0.03 | 0.05 | 0.02 | 0.00 | 0.01 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | 0.20 | -4.21% | 5.27% | 41.8% |
| 2 | -1.13 | -0.26 | -7.41% | 5.44% | 43.2% |
| 5 | -1.18 | -0.18 | -7.69% | 6.30% | 50.0% |
| 10 | -1.51 | -0.58 | -10.09% | 5.97% | 47.4% |
| 20 | -1.50 | -0.67 | -9.93% | 5.22% | 41.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | -0.44 | -0.46 | -0.28 | -0.28 | -0.31 | 0.07 | 0.35 | -0.19 | -0.08 | 0.09 | -0.23 | -0.31 | -0.09 | 0.17 | -0.23 | -0.10 | 0.22 | -0.44 | -0.41 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.13 | 0.94 | 0.01 |
| 2013 | -1.00 | -1.15 | -2.27 |
| 2014 | 0.07 | 0.81 | 0.06 |
| 2015 | 1.23 | 1.87 | 1.07 |
| 2016 | 1.13 | 0.91 | 0.29 |
| 2017 | -0.73 | -1.27 | -2.42 |
| 2018 | -0.60 | -1.26 | -2.09 |
| 2019 | -0.68 | -0.36 | -1.23 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.25 | -0.14 |
