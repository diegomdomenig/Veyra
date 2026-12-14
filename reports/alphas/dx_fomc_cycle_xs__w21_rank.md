# dx_fomc_cycle_xs__w21_rank

FOMC cycle: long speculative (21-session volatility) names in even weeks since the last FOMC meeting, short them in odd weeks (industry-neutral only: the bet is the volatility factor's timing) [w=21, rank].

Family D, catalogue idea R6; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.35 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, best half-life | 0.27 |
| **Sharpe, net of 5 bps/side** | **-0.97** |
| Sharpe, net, traded one session later | -1.54 |
| Sharpe, net of the cost model ($100M) | -2.18 |
| annual return, net of 5 bps | -5.04% |
| daily turnover | 49.2% |
| cost-model cost a year | 12.77% |
| long leg / short leg excess return a year | 0.99% / 0.40% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.04 | 0.01 | 0.01 | 0.01 | -0.02 | 0.00 | 0.02 | -0.05 | 0.03 | -0.00 | 0.03 | 0.04 | 0.02 | 0.00 | 0.01 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.97 | 0.27 | -5.04% | 6.19% | 49.2% |
| 2 | -1.55 | -0.24 | -7.62% | 6.19% | 49.1% |
| 5 | -1.68 | -0.20 | -7.61% | 6.44% | 51.1% |
| 10 | -1.85 | -0.47 | -8.07% | 5.76% | 45.7% |
| 20 | -1.75 | -0.58 | -7.46% | 4.75% | 37.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | -0.49 | -0.38 | -0.20 | -0.30 | -0.28 | 0.09 | 0.27 | -0.36 | -0.11 | 0.08 | -0.25 | -0.20 | -0.02 | 0.11 | -0.28 | -0.12 | 0.10 | -0.51 | -0.40 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.08 | 1.01 | -0.23 |
| 2013 | -0.96 | -0.94 | -2.64 |
| 2014 | 0.37 | 0.81 | -0.38 |
| 2015 | 1.41 | 2.00 | 0.76 |
| 2016 | 1.21 | 0.98 | 0.10 |
| 2017 | -0.75 | -1.21 | -3.04 |
| 2018 | -1.03 | -1.36 | -2.61 |
| 2019 | -0.38 | -0.24 | -1.47 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.25 | -0.16 |
