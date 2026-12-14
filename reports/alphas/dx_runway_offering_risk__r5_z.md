# dx_runway_offering_risk__r5_z

Offering risk: minus 1 / cash runway (quarters of trailing free-cash burn covered by cash and short-term investments) x (1 + rank of the 63-session return), for names with runway under r quarters and a shelf (S-3/F-3) filed in the last three years; 0 for 60 sessions after a 424B4/424B5 offering and for everyone else [r=5, z].

Family D, catalogue idea CA9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0059 |
| IC information ratio, annualised | -1.01 |
| IC t-stat (Newey-West, 10 lags) | -2.91 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0119 / -2.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.74 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, best half-life | 0.52 |
| **Sharpe, net of 5 bps/side** | **0.33** |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 1.01% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year | -1.78% / 3.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.09 | -0.05 | 0.03 | 0.01 | 0.01 | 0.04 | 0.01 | -0.02 | -0.02 | -0.03 | -0.03 | 0.14 | -0.03 | -0.07 | 0.04 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.27 | 0.00% | 0.61% | 4.9% |
| 2 | 0.06 | 0.27 | 0.18% | 0.44% | 3.5% |
| 5 | 0.14 | 0.35 | 0.45% | 0.39% | 3.1% |
| 10 | 0.24 | 0.44 | 0.76% | 0.36% | 2.9% |
| 20 | 0.33 | 0.52 | 1.01% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.59 | -0.59 | -0.62 | -0.60 | -0.59 | -0.58 | -0.60 | -0.61 | -0.64 | -0.67 | -0.69 | -0.68 | -0.67 | -0.68 | -0.67 | -0.68 | -0.68 | -0.68 | -0.67 | -0.62 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.77 | 2.55 | 2.34 |
| 2013 | -0.53 | -0.86 | -1.06 |
| 2014 | -0.86 | 0.40 | 0.23 |
| 2015 | -0.68 | 0.19 | -0.01 |
| 2016 | -0.81 | -0.67 | -0.86 |
| 2017 | -0.25 | 0.76 | 0.57 |
| 2018 | -0.66 | 1.42 | 1.21 |
| 2019 | -0.20 | 0.70 | 0.53 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.39 | -0.64 | -0.55 |
