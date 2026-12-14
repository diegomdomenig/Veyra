# dx_slot_momentum_open__l126_rank

POST-HOC: t(09:30-10:00) + t(10:00-15:30) - t(15:30->close) slot returns over L-21 sessions, skipping 21 [L=126, rank].

Family D, catalogue idea M1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 3.95 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, best half-life | 1.01 |
| **Sharpe, net of 5 bps/side** | **0.64** |
| Sharpe, net, traded one session later | 0.65 |
| Sharpe, net of the cost model ($100M) | 0.60 |
| annual return, net of 5 bps | 1.03% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.40% |
| long leg / short leg excess return a year | 0.87% / 0.73% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.12 | -0.14 | 0.07 | 0.05 | -0.11 | 0.38 | 0.09 | 0.07 | 0.16 | -0.16 | -0.10 | 0.04 | -0.05 | -0.05 | 0.25 | 0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.89 | -0.25% | 1.41% | 11.2% |
| 2 | 0.36 | 0.94 | 0.58% | 0.67% | 5.3% |
| 5 | 0.52 | 0.98 | 0.82% | 0.48% | 3.8% |
| 10 | 0.58 | 0.99 | 0.93% | 0.39% | 3.1% |
| 20 | 0.64 | 1.01 | 1.03% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.44 | 0.43 | 0.45 | 0.47 | 0.48 | 0.49 | 0.50 | 0.50 | 0.50 | 0.51 | 0.50 | 0.50 | 0.49 | 0.49 | 0.49 | 0.49 | 0.49 | 0.49 | 0.47 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.49 | 0.19 | -0.11 |
| 2013 | 0.55 | 1.52 | 1.08 |
| 2014 | 0.58 | 1.78 | 1.37 |
| 2015 | 0.41 | 0.65 | 0.32 |
| 2016 | 0.30 | 1.26 | 0.86 |
| 2017 | 0.32 | 1.36 | 0.94 |
| 2018 | 0.40 | 1.09 | 0.76 |
| 2019 | 0.40 | 0.76 | 0.40 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.34 | 0.49 |
