# dx_analyst_down_drift__h20_rank

Minus the number of brokers downgrading (Benzinga analyst headlines, 15:30 rule) when the previous session's residual was within 2 sigma and no earnings release was known that session or the one before; linear decay over h sessions [h=20, rank].

Family D, catalogue idea AN1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.17 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, best half-life | 0.51 |
| **Sharpe, net of 5 bps/side** | **-0.51** |
| Sharpe, net, traded one session later | -1.00 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | -0.95% |
| daily turnover | 13.0% |
| cost-model cost a year | 2.92% |
| long leg / short leg excess return a year | -0.12% / 1.06% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.08 | 0.13 | -0.04 | 0.05 | 0.01 | 0.24 | -0.04 | 0.16 | -0.19 | -0.10 | -0.12 | -0.12 | -0.09 | 0.10 | 0.14 | -0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | 0.51 | -0.95% | 1.64% | 13.0% |
| 2 | -0.63 | 0.14 | -1.15% | 1.15% | 9.1% |
| 5 | -0.80 | -0.10 | -1.38% | 0.95% | 7.6% |
| 10 | -0.87 | -0.24 | -1.42% | 0.78% | 6.2% |
| 20 | -0.82 | -0.28 | -1.30% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.19 | -0.23 | -0.23 | -0.20 | -0.23 | -0.27 | -0.31 | -0.40 | -0.39 | -0.40 | -0.35 | -0.35 | -0.25 | -0.22 | -0.18 | -0.12 | -0.12 | -0.13 | -0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.08 | 1.20 | 0.14 |
| 2013 | 0.06 | 1.83 | 0.58 |
| 2014 | -0.19 | 0.66 | -0.43 |
| 2015 | -0.81 | 1.34 | 0.54 |
| 2016 | 0.09 | -0.58 | -1.60 |
| 2017 | -0.61 | 0.04 | -1.10 |
| 2018 | 0.10 | -0.36 | -1.35 |
| 2019 | -0.02 | 0.03 | -1.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.29 | -0.20 |
