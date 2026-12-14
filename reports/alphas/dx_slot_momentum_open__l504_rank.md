# dx_slot_momentum_open__l504_rank

POST-HOC: t(09:30-10:00) + t(10:00-15:30) - t(15:30->close) slot returns over L-21 sessions, skipping 21 [L=504, rank].

Family D, catalogue idea M1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.62 |
| IC t-stat (Newey-West, 10 lags) | 4.71 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 1.16 |
| Sharpe, gross, best half-life | 1.22 |
| **Sharpe, net of 5 bps/side** | **0.88** |
| Sharpe, net, traded one session later | 0.86 |
| Sharpe, net of the cost model ($100M) | 0.85 |
| annual return, net of 5 bps | 1.34% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.32% |
| long leg / short leg excess return a year | 1.12% / 0.71% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 87% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.08 | -0.33 | 0.15 | 0.02 | -0.16 | 0.24 | 0.09 | 0.09 | 0.19 | -0.05 | -0.05 | 0.19 | 0.06 | -0.14 | 0.30 | 0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.61 | 1.16 | 0.93% | 0.61% | 4.9% |
| 2 | 0.84 | 1.22 | 1.30% | 0.34% | 2.7% |
| 5 | 0.88 | 1.22 | 1.34% | 0.28% | 2.2% |
| 10 | 0.87 | 1.20 | 1.33% | 0.25% | 2.0% |
| 20 | 0.87 | 1.18 | 1.30% | 0.23% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.53 | 0.53 | 0.53 | 0.53 | 0.53 | 0.53 | 0.53 | 0.52 | 0.51 | 0.51 | 0.51 | 0.51 | 0.49 | 0.50 | 0.49 | 0.49 | 0.49 | 0.48 | 0.46 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.55 | 0.33 | 0.08 |
| 2013 | 0.92 | 1.77 | 1.46 |
| 2014 | 0.60 | 2.06 | 1.66 |
| 2015 | 0.54 | 0.37 | 0.03 |
| 2016 | 0.68 | 3.07 | 2.73 |
| 2017 | 0.37 | 1.49 | 1.06 |
| 2018 | 0.10 | 0.40 | 0.04 |
| 2019 | 0.54 | 0.51 | 0.15 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.45 | 0.52 |
