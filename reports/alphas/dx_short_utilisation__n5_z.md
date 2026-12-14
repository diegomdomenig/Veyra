# dx_short_utilisation__n5_z

Minus short interest (shares x price) over the dollar value of 13F holdings (lendable-supply proxy), 5-session mean (THIN: 2018-2019 only) [n=5, z].

Family D, catalogue idea S9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0039 |
| IC information ratio, annualised | -1.00 |
| IC t-stat (Newey-West, 10 lags) | -1.16 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, best half-life | -0.15 |
| **Sharpe, net of 5 bps/side** | **-0.32** |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 1.2% |
| cost-model cost a year | 0.22% |
| long leg / short leg excess return a year | -0.12% / -0.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 25% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | -0.15 | 0.11 | -0.01 | -0.11 | -0.22 | -0.08 | -0.05 | 0.02 | 0.15 | 0.10 | 0.19 | 0.10 | -0.12 | 0.12 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | -0.15 | -0.40% | 0.15% | 1.2% |
| 2 | -0.34 | -0.20 | -0.43% | 0.12% | 0.9% |
| 5 | -0.38 | -0.25 | -0.47% | 0.10% | 0.8% |
| 10 | -0.38 | -0.26 | -0.48% | 0.09% | 0.7% |
| 20 | -0.35 | -0.24 | -0.44% | 0.08% | 0.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.39 | -0.42 | -0.41 | -0.41 | -0.42 | -0.44 | -0.45 | -0.46 | -0.45 | -0.41 | -0.41 | -0.40 | -0.39 | -0.39 | -0.39 | -0.38 | -0.37 | -0.38 | -0.39 | -0.39 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | nan | n/a | n/a |
| 2015 | nan | n/a | n/a |
| 2016 | nan | n/a | n/a |
| 2017 | nan | n/a | n/a |
| 2018 | -1.11 | -1.67 | -2.05 |
| 2019 | 0.30 | 0.91 | 0.61 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.36 | -0.44 |
