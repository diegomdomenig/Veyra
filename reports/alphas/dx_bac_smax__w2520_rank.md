# dx_bac_smax__w2520_rank

Minus the correlation of 3-session returns with the market's over W sessions (betting against correlation) [W=2520, rank].

Family D, catalogue idea V6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 0.95 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, best half-life | 0.23 |
| **Sharpe, net of 5 bps/side** | **0.03** |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.31% |
| long leg / short leg excess return a year | 0.38% / 0.23% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.20 | 0.38 | -0.15 | 0.10 | 0.21 | 0.46 | 0.03 | 0.35 | -0.16 | -0.34 | -0.33 | -0.37 | -0.42 | 0.26 | 0.63 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.16 | -0.25% | 0.42% | 3.3% |
| 2 | -0.06 | 0.16 | -0.14% | 0.30% | 2.4% |
| 5 | -0.03 | 0.17 | -0.08% | 0.27% | 2.1% |
| 10 | 0.00 | 0.20 | 0.00% | 0.25% | 2.0% |
| 20 | 0.03 | 0.23 | 0.09% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.19 | 0.18 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 | 0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.55 | -0.75 | -1.01 |
| 2013 | -0.52 | -0.44 | -0.77 |
| 2014 | 0.76 | 1.22 | 1.02 |
| 2015 | 1.23 | 1.66 | 1.48 |
| 2016 | -0.73 | -1.51 | -1.68 |
| 2017 | -0.08 | 0.43 | 0.18 |
| 2018 | 1.16 | 1.53 | 1.33 |
| 2019 | 0.28 | -0.23 | -0.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.21 | 0.49 |
