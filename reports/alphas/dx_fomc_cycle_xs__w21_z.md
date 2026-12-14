# dx_fomc_cycle_xs__w21_z

FOMC cycle: long speculative (21-session volatility) names in even weeks since the last FOMC meeting, short them in odd weeks (industry-neutral only: the bet is the volatility factor's timing) [w=21, z].

Family D, catalogue idea R6; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.29 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, best half-life | 0.32 |
| **Sharpe, net of 5 bps/side** | **-0.72** |
| Sharpe, net, traded one session later | -1.31 |
| Sharpe, net of the cost model ($100M) | -2.28 |
| annual return, net of 5 bps | -4.44% |
| daily turnover | 49.0% |
| cost-model cost a year | 16.27% |
| long leg / short leg excess return a year | 0.83% / 1.14% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.03 | 0.03 | 0.01 | -0.00 | -0.02 | 0.01 | 0.03 | -0.05 | 0.02 | -0.00 | 0.03 | 0.05 | 0.01 | 0.00 | 0.01 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 0.32 | -4.44% | 6.18% | 49.0% |
| 2 | -1.28 | -0.17 | -7.48% | 6.22% | 49.4% |
| 5 | -1.44 | -0.22 | -7.89% | 6.42% | 51.0% |
| 10 | -1.64 | -0.52 | -8.74% | 5.74% | 45.6% |
| 20 | -1.59 | -0.64 | -8.38% | 4.74% | 37.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | -0.44 | -0.34 | -0.18 | -0.24 | -0.26 | 0.08 | 0.28 | -0.31 | -0.12 | 0.06 | -0.24 | -0.20 | -0.02 | 0.11 | -0.26 | -0.10 | 0.15 | -0.45 | -0.38 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.97 | 1.15 | -0.05 |
| 2013 | -0.93 | -0.95 | -2.38 |
| 2014 | 0.27 | 1.04 | 0.14 |
| 2015 | 1.20 | 1.80 | 0.86 |
| 2016 | 1.16 | 0.90 | 0.16 |
| 2017 | -0.55 | -1.30 | -2.87 |
| 2018 | -1.02 | -1.27 | -2.35 |
| 2019 | -0.40 | -0.13 | -1.23 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.30 | -0.28 |
