# dx_hf_crowding_unwind__w21_rank

Crowding unwind: minus fast-active (high-turnover, <= 500 positions) 13F holdings over 21-session dollar volume x holders' negative 21-session book-return z, on high-VIX sessions only [w=21, rank].

Family D, catalogue idea O12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.91 |
| IC t-stat (Newey-West, 10 lags) | 1.62 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, best half-life | 0.93 |
| **Sharpe, net of 5 bps/side** | **0.43** |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 0.81% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year | 1.30% / 0.47% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.15 | -0.08 | 0.06 | -0.02 | -0.02 | 0.06 | 0.15 | -0.11 | 0.04 | 0.05 | -0.06 | -0.02 | -0.06 | 0.02 | 0.07 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.18 | 0.92 | -1.65% | 2.81% | 22.3% |
| 2 | 0.03 | 0.50 | 0.14% | 1.82% | 14.4% |
| 5 | -0.00 | 0.55 | -0.01% | 1.21% | 9.6% |
| 10 | 0.22 | 0.80 | 0.43% | 0.91% | 7.2% |
| 20 | 0.43 | 0.93 | 0.81% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.28 | 0.38 | 0.28 | 0.14 | 0.21 | 0.18 | 0.11 | 0.17 | 0.20 | 0.18 | 0.19 | 0.08 | 0.08 | 0.11 | 0.16 | 0.12 | -0.08 | -0.05 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.82 | 0.48 | 0.05 |
| 2013 | 0.46 | 1.10 | 0.45 |
| 2014 | 1.20 | 1.38 | 0.80 |
| 2015 | -0.23 | 0.65 | 0.04 |
| 2016 | 0.96 | 1.50 | 1.14 |
| 2017 | 0.41 | 1.08 | 0.57 |
| 2018 | 0.83 | 1.80 | 1.25 |
| 2019 | -0.95 | -0.67 | -1.15 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.41 | 0.37 |
