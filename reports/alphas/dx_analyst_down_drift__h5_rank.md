# dx_analyst_down_drift__h5_rank

Minus the number of brokers downgrading (Benzinga analyst headlines, 15:30 rule) when the previous session's residual was within 2 sigma and no earnings release was known that session or the one before; linear decay over h sessions [h=5, rank].

Family D, catalogue idea AN1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0035 |
| IC information ratio, annualised | -0.64 |
| IC t-stat (Newey-West, 10 lags) | -1.90 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, best half-life | -0.08 |
| **Sharpe, net of 5 bps/side** | **-0.72** |
| Sharpe, net, traded one session later | -0.78 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -1.25% |
| daily turnover | 6.9% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year | -0.36% / 0.22% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.08 | 0.16 | -0.07 | 0.07 | -0.00 | 0.39 | -0.08 | 0.27 | -0.17 | -0.18 | -0.17 | -0.17 | -0.13 | 0.14 | 0.27 | -1.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | 0.76 | -3.52% | 5.70% | 45.3% |
| 2 | -0.87 | 0.55 | -2.19% | 3.32% | 26.4% |
| 5 | -0.74 | 0.37 | -1.55% | 2.07% | 16.4% |
| 10 | -0.73 | 0.12 | -1.36% | 1.34% | 10.6% |
| 20 | -0.72 | -0.08 | -1.25% | 0.87% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.35 | -0.17 | -0.37 | -0.31 | -0.31 | -0.19 | -0.15 | -0.02 | -0.15 | -0.27 | -0.22 | -0.40 | -0.52 | -0.21 | -0.13 | -0.07 | -0.08 | -0.01 | -0.14 | -0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.69 | 0.45 | -0.26 |
| 2013 | 0.41 | 1.10 | 0.35 |
| 2014 | -0.25 | 0.62 | -0.03 |
| 2015 | -0.95 | 0.64 | 0.08 |
| 2016 | -1.04 | -1.34 | -1.89 |
| 2017 | 0.28 | 0.27 | -0.43 |
| 2018 | -0.54 | -1.73 | -2.39 |
| 2019 | 0.01 | -0.28 | -0.96 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.45 | -0.45 | -0.32 |
