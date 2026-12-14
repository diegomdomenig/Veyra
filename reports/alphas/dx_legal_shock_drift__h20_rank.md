# dx_legal_shock_drift__h20_rank

Legal shocks: -1 after a session with a material (>= 2) Jev legal article pointing down and a market-model residual below -2%; linear decay over h sessions [h=20, rank].

Family D, catalogue idea NW8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0033 |
| IC information ratio, annualised | -0.57 |
| IC t-stat (Newey-West, 10 lags) | -1.67 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, best half-life | 0.43 |
| **Sharpe, net of 5 bps/side** | **0.17** |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | 1.45% |
| daily turnover | 16.5% |
| cost-model cost a year | 7.52% |
| long leg / short leg excess return a year | 0.14% / 3.61% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.00 | -0.07 | 0.02 | -0.04 | -0.07 | 0.08 | 0.15 | 0.02 | -0.01 | 0.03 | -0.05 | -0.02 | -0.06 | 0.11 | 0.06 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.43 | 1.45% | 2.07% | 16.5% |
| 2 | 0.16 | 0.38 | 1.16% | 1.36% | 10.8% |
| 5 | 0.10 | 0.32 | 0.62% | 1.03% | 8.2% |
| 10 | 0.03 | 0.23 | 0.15% | 0.80% | 6.3% |
| 20 | -0.03 | 0.15 | -0.16% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.33 | -0.26 | -0.22 | -0.14 | -0.21 | -0.22 | -0.18 | -0.20 | -0.17 | -0.20 | -0.30 | -0.27 | -0.22 | -0.11 | -0.16 | -0.17 | -0.17 | -0.23 | -0.30 | -0.25 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.39 | -1.80 | -2.15 |
| 2013 | -1.10 | 0.75 | 0.42 |
| 2014 | -0.53 | 0.15 | -0.01 |
| 2015 | -0.87 | 0.93 | 0.62 |
| 2016 | 0.26 | 0.95 | 0.69 |
| 2017 | -0.11 | 0.68 | 0.31 |
| 2018 | 0.59 | 1.43 | 1.10 |
| 2019 | 0.48 | 0.67 | 0.40 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | -0.55 | -0.50 |
