# dx_arb_net_position__n6_z

Arbitrage net position: z of the quarterly change in hedge-fund (Form ADV) 13F ownership minus z of the log change in short interest over ~6 reports (THIN: 2018-2019 only) [n=6, z].

Family D, catalogue idea S10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -0.47 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, best half-life | -0.12 |
| **Sharpe, net of 5 bps/side** | **-0.34** |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 0.9% |
| cost-model cost a year | 0.15% |
| long leg / short leg excess return a year | -0.15% / 0.06% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 21% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.03 | 0.04 | 0.04 | 0.01 | -0.02 | 0.17 | 0.02 | 0.06 | 0.03 | -0.13 | 0.03 | -0.07 | 0.02 | 0.04 | 0.05 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | -0.20 | -0.48% | 0.28% | 2.2% |
| 2 | -0.62 | -0.28 | -0.47% | 0.20% | 1.6% |
| 5 | -0.54 | -0.26 | -0.42% | 0.16% | 1.3% |
| 10 | -0.45 | -0.21 | -0.35% | 0.13% | 1.1% |
| 20 | -0.34 | -0.12 | -0.26% | 0.11% | 0.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.16 | -0.19 | -0.21 | -0.21 | -0.21 | -0.27 | -0.26 | -0.22 | -0.16 | -0.18 | -0.15 | -0.15 | -0.15 | -0.15 | -0.12 | -0.12 | -0.12 | -0.11 | -0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | nan | n/a | n/a |
| 2015 | nan | n/a | n/a |
| 2016 | nan | n/a | n/a |
| 2017 | nan | n/a | n/a |
| 2018 | 0.10 | -1.25 | -1.68 |
| 2019 | -0.21 | 0.55 | 0.12 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.52 | 0.30 |
