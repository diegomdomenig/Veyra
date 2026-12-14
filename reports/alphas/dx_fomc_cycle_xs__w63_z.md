# dx_fomc_cycle_xs__w63_z

FOMC cycle: long speculative (63-session volatility) names in even weeks since the last FOMC meeting, short them in odd weeks (industry-neutral only: the bet is the volatility factor's timing) [w=63, z].

Family D, catalogue idea R6; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.30 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, best half-life | 0.25 |
| **Sharpe, net of 5 bps/side** | **-0.63** |
| Sharpe, net, traded one session later | -1.14 |
| Sharpe, net of the cost model ($100M) | -2.22 |
| annual return, net of 5 bps | -4.10% |
| daily turnover | 43.2% |
| cost-model cost a year | 16.27% |
| long leg / short leg excess return a year | 0.71% / 0.89% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | 0.01 | 0.00 | -0.00 | -0.02 | -0.00 | 0.02 | -0.05 | 0.03 | -0.00 | 0.03 | 0.06 | 0.02 | -0.00 | 0.01 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | 0.25 | -4.10% | 5.45% | 43.2% |
| 2 | -1.16 | -0.24 | -7.48% | 5.66% | 44.9% |
| 5 | -1.29 | -0.21 | -8.05% | 6.49% | 51.5% |
| 10 | -1.53 | -0.53 | -9.65% | 6.05% | 48.0% |
| 20 | -1.55 | -0.68 | -9.65% | 5.16% | 40.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | -0.40 | -0.40 | -0.24 | -0.28 | -0.33 | 0.05 | 0.31 | -0.20 | -0.06 | 0.12 | -0.21 | -0.24 | -0.09 | 0.13 | -0.26 | -0.14 | 0.17 | -0.43 | -0.41 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.95 | 0.86 | -0.12 |
| 2013 | -0.89 | -0.96 | -2.13 |
| 2014 | 0.23 | 0.92 | 0.14 |
| 2015 | 1.38 | 1.97 | 1.16 |
| 2016 | 1.11 | 0.84 | 0.19 |
| 2017 | -0.64 | -1.15 | -2.39 |
| 2018 | -0.72 | -1.31 | -2.19 |
| 2019 | -0.61 | -0.32 | -1.23 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.31 | -0.17 |
