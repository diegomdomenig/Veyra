# dx_jump_overnight_beta__w126_rank

Jump beta: 5-minute beta on SPY over SPY jump buckets (to 15:30) in the last W sessions [W=126, rank].

Family D, catalogue idea M3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.25 |
| IC t-stat (Newey-West, 10 lags) | -0.76 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.57 |
| Sharpe, gross, best half-life | -0.42 |
| **Sharpe, net of 5 bps/side** | **-0.76** |
| Sharpe, net, traded one session later | -0.71 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -1.37% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.50% |
| long leg / short leg excess return a year | -0.50% / -0.29% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 95% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.10 | 0.09 | -0.06 | 0.01 | 0.21 | 0.22 | -0.03 | 0.20 | -0.17 | -0.18 | -0.08 | -0.06 | -0.15 | 0.12 | 0.17 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.20 | -0.57 | -2.19% | 0.91% | 7.2% |
| 2 | -1.03 | -0.57 | -1.88% | 0.58% | 4.6% |
| 5 | -0.96 | -0.56 | -1.74% | 0.46% | 3.7% |
| 10 | -0.87 | -0.51 | -1.57% | 0.40% | 3.2% |
| 20 | -0.76 | -0.42 | -1.37% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.10 | -0.08 | -0.10 | -0.12 | -0.12 | -0.09 | -0.09 | -0.08 | -0.10 | -0.08 | -0.08 | -0.08 | -0.06 | -0.08 | -0.08 | -0.09 | -0.10 | -0.08 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.43 | 0.03 | -0.36 |
| 2013 | -0.37 | -0.63 | -1.03 |
| 2014 | -0.03 | 0.27 | -0.16 |
| 2015 | -0.04 | -0.45 | -0.76 |
| 2016 | -0.47 | -2.17 | -2.45 |
| 2017 | 0.32 | 0.39 | 0.09 |
| 2018 | 0.18 | 0.39 | 0.11 |
| 2019 | 0.07 | -0.86 | -1.26 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.40 | -0.12 | 0.30 |
