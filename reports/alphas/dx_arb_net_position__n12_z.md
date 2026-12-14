# dx_arb_net_position__n12_z

Arbitrage net position: z of the quarterly change in hedge-fund (Form ADV) 13F ownership minus z of the log change in short interest over ~12 reports (THIN: 2018-2019 only) [n=12, z].

Family D, catalogue idea S10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.27 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, best half-life | -0.10 |
| **Sharpe, net of 5 bps/side** | **-0.29** |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 0.7% |
| cost-model cost a year | 0.11% |
| long leg / short leg excess return a year | -0.17% / 0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 18% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.06 | 0.04 | 0.03 | 0.03 | 0.00 | 0.18 | 0.04 | 0.07 | 0.04 | -0.14 | 0.01 | -0.10 | -0.01 | 0.08 | 0.06 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | -0.19 | -0.38% | 0.20% | 1.6% |
| 2 | -0.52 | -0.24 | -0.36% | 0.15% | 1.2% |
| 5 | -0.46 | -0.23 | -0.33% | 0.12% | 0.9% |
| 10 | -0.39 | -0.18 | -0.27% | 0.10% | 0.8% |
| 20 | -0.29 | -0.10 | -0.20% | 0.08% | 0.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.08 | -0.08 | -0.07 | -0.12 | -0.15 | -0.19 | -0.21 | -0.16 | -0.10 | -0.11 | -0.05 | -0.06 | -0.06 | -0.03 | 0.01 | -0.00 | -0.01 | -0.00 | -0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | nan | n/a | n/a |
| 2015 | nan | n/a | n/a |
| 2016 | nan | n/a | n/a |
| 2017 | nan | n/a | n/a |
| 2018 | -0.03 | -1.01 | -1.35 |
| 2019 | -0.06 | 0.33 | -0.08 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.68 | 0.53 |
