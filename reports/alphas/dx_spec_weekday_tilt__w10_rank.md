# dx_spec_weekday_tilt__w10_rank

Speculative score (rank mean of idiosyncratic vol, MAX and unprofitability) long into Fridays, short into Mondays (Birru 2018) [W=10, rank].

Family D, catalogue idea C5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.51 |
| IC t-stat (Newey-West, 10 lags) | 2.84 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, best half-life | 0.28 |
| **Sharpe, net of 5 bps/side** | **-3.35** |
| Sharpe, net, traded one session later | -4.03 |
| Sharpe, net of the cost model ($100M) | -6.04 |
| annual return, net of 5 bps | -5.22% |
| daily turnover | 42.7% |
| cost-model cost a year | 11.05% |
| long leg / short leg excess return a year | 0.21% / 0.16% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.03 | 0.05 | -0.01 | -0.03 | 0.05 | 0.14 | 0.03 | 0.05 | 0.02 | -0.06 | -0.04 | -0.08 | -0.01 | 0.06 | 0.04 | -3.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.83 | 0.80 | -9.14% | 9.77% | 77.6% |
| 2 | -5.23 | 0.52 | -8.29% | 8.80% | 69.8% |
| 5 | -4.53 | 0.65 | -7.06% | 7.75% | 61.5% |
| 10 | -3.99 | 0.50 | -6.15% | 6.63% | 52.6% |
| 20 | -3.35 | 0.28 | -5.22% | 5.38% | 42.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | -0.01 | -0.45 | 0.10 | 0.01 | 0.03 | 0.14 | -0.28 | 0.08 | 0.16 | -0.18 | 0.27 | -0.24 | 0.08 | -0.08 | 0.08 | -0.07 | 0.07 | 0.11 | -0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.45 | -0.37 | -4.10 |
| 2013 | 0.93 | 0.91 | -3.71 |
| 2014 | 0.42 | -0.16 | -4.81 |
| 2015 | 1.65 | -1.28 | -5.05 |
| 2016 | 0.21 | -0.30 | -3.51 |
| 2017 | 0.21 | 2.31 | -1.14 |
| 2018 | -0.65 | 0.29 | -3.20 |
| 2019 | 0.33 | 0.72 | -2.30 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.27 | 0.49 |
