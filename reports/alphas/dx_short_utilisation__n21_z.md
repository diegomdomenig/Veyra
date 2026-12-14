# dx_short_utilisation__n21_z

Minus short interest (shares x price) over the dollar value of 13F holdings (lendable-supply proxy), 21-session mean (THIN: 2018-2019 only) [n=21, z].

Family D, catalogue idea S9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0039 |
| IC information ratio, annualised | -0.98 |
| IC t-stat (Newey-West, 10 lags) | -1.14 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, best half-life | -0.21 |
| **Sharpe, net of 5 bps/side** | **-0.32** |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 0.7% |
| cost-model cost a year | 0.13% |
| long leg / short leg excess return a year | -0.13% / -0.14% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 25% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | -0.16 | 0.10 | -0.01 | -0.11 | -0.28 | -0.05 | -0.05 | 0.02 | 0.16 | 0.09 | 0.20 | 0.10 | -0.11 | 0.15 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | -0.19 | -0.42% | 0.12% | 1.0% |
| 2 | -0.35 | -0.22 | -0.44% | 0.10% | 0.8% |
| 5 | -0.37 | -0.24 | -0.47% | 0.09% | 0.7% |
| 10 | -0.36 | -0.24 | -0.46% | 0.09% | 0.7% |
| 20 | -0.32 | -0.21 | -0.41% | 0.08% | 0.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.39 | -0.40 | -0.40 | -0.39 | -0.39 | -0.40 | -0.41 | -0.43 | -0.44 | -0.40 | -0.41 | -0.41 | -0.40 | -0.41 | -0.42 | -0.41 | -0.40 | -0.40 | -0.39 | -0.38 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | nan | n/a | n/a |
| 2015 | nan | n/a | n/a |
| 2016 | nan | n/a | n/a |
| 2017 | nan | n/a | n/a |
| 2018 | -1.13 | -1.76 | -2.01 |
| 2019 | 0.34 | 0.81 | 0.60 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.37 | -0.38 |
