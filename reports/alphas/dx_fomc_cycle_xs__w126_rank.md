# dx_fomc_cycle_xs__w126_rank

FOMC cycle: long speculative (126-session volatility) names in even weeks since the last FOMC meeting, short them in odd weeks (industry-neutral only: the bet is the volatility factor's timing) [w=126, rank].

Family D, catalogue idea R6; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.26 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, best half-life | 0.22 |
| **Sharpe, net of 5 bps/side** | **-0.79** |
| Sharpe, net, traded one session later | -1.30 |
| Sharpe, net of the cost model ($100M) | -1.95 |
| annual return, net of 5 bps | -4.32% |
| daily turnover | 41.8% |
| cost-model cost a year | 11.91% |
| long leg / short leg excess return a year | 0.98% / 0.22% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.03 | 0.01 | 0.01 | 0.01 | -0.01 | 0.00 | 0.02 | -0.06 | 0.03 | 0.00 | 0.03 | 0.05 | 0.02 | 0.00 | 0.01 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | 0.22 | -4.32% | 5.27% | 41.8% |
| 2 | -1.32 | -0.28 | -7.21% | 5.42% | 43.0% |
| 5 | -1.44 | -0.22 | -7.70% | 6.27% | 49.8% |
| 10 | -1.71 | -0.58 | -9.28% | 5.92% | 47.0% |
| 20 | -1.65 | -0.63 | -8.77% | 5.18% | 41.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | -0.49 | -0.48 | -0.28 | -0.34 | -0.34 | 0.07 | 0.35 | -0.27 | -0.08 | 0.09 | -0.26 | -0.30 | -0.09 | 0.15 | -0.25 | -0.09 | 0.20 | -0.47 | -0.41 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.22 | 0.93 | -0.07 |
| 2013 | -1.01 | -0.96 | -2.29 |
| 2014 | 0.25 | 0.73 | -0.24 |
| 2015 | 1.35 | 2.01 | 0.97 |
| 2016 | 1.16 | 0.86 | 0.11 |
| 2017 | -0.94 | -1.25 | -2.66 |
| 2018 | -0.68 | -1.15 | -2.13 |
| 2019 | -0.59 | -0.30 | -1.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.25 | -0.03 |
