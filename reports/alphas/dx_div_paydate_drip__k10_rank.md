# dx_div_paydate_drip__k10_rank

Dividend pay date: yield, long at the close before the pay date, short for the 10 sessions after it (pay date used from the session after the declaration) [k=10, rank].

Family D, catalogue idea F11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.58 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, best half-life | 0.15 |
| **Sharpe, net of 5 bps/side** | **-0.73** |
| Sharpe, net, traded one session later | -0.74 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -1.15% |
| daily turnover | 9.0% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year | 0.04% / 0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | 0.21 | -0.07 | 0.09 | 0.18 | 0.44 | -0.01 | 0.34 | -0.10 | -0.51 | -0.23 | -0.28 | -0.30 | 0.19 | 0.50 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.38 | 0.40 | -4.79% | 5.11% | 40.6% |
| 2 | -2.19 | 0.10 | -2.97% | 2.86% | 22.7% |
| 5 | -1.58 | 0.17 | -2.10% | 2.07% | 16.5% |
| 10 | -1.10 | 0.20 | -1.54% | 1.57% | 12.5% |
| 20 | -0.73 | 0.15 | -1.15% | 1.13% | 9.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.25 | 0.20 | 0.10 | 0.32 | 0.26 | 0.19 | 0.09 | 0.07 | 0.13 | 0.18 | 0.24 | 0.28 | 0.21 | 0.10 | 0.08 | 0.29 | 0.12 | 0.21 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.42 | 0.28 | -0.81 |
| 2013 | 0.25 | 1.05 | -0.02 |
| 2014 | 0.93 | 0.73 | -0.51 |
| 2015 | 0.33 | 1.16 | 0.35 |
| 2016 | 0.48 | -3.36 | -4.08 |
| 2017 | 0.28 | 1.10 | 0.12 |
| 2018 | -0.44 | 0.96 | 0.16 |
| 2019 | 0.03 | 0.41 | -0.36 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.24 | 0.30 |
