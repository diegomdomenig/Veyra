# dx_runway_offering_risk

Offering risk: minus 1 / cash runway (quarters of trailing free-cash burn covered by cash and short-term investments) x (1 + rank of the 63-session return), for names with runway under r quarters and a shelf (S-3/F-3) filed in the last three years; 0 for 60 sessions after a 424B4/424B5 offering and for everyone else [r=5, rank].

Family D, catalogue idea CA9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0071 |
| IC information ratio, annualised | -1.13 |
| IC t-stat (Newey-West, 10 lags) | -3.35 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0084 / 1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.25 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, best half-life | 0.54 |
| **Sharpe, net of 5 bps/side** | **0.35** |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 1.08% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year | -1.71% / 3.35% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.10 | -0.06 | 0.04 | 0.01 | -0.01 | 0.05 | 0.03 | -0.05 | 0.00 | -0.03 | -0.04 | 0.22 | -0.00 | -0.05 | 0.07 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.45 | 0.65% | 0.55% | 4.3% |
| 2 | 0.21 | 0.42 | 0.66% | 0.43% | 3.4% |
| 5 | 0.23 | 0.44 | 0.74% | 0.39% | 3.1% |
| 10 | 0.29 | 0.49 | 0.91% | 0.37% | 2.9% |
| 20 | 0.35 | 0.54 | 1.08% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.71 | -0.71 | -0.74 | -0.69 | -0.68 | -0.69 | -0.73 | -0.77 | -0.79 | -0.80 | -0.82 | -0.82 | -0.81 | -0.80 | -0.78 | -0.78 | -0.78 | -0.80 | -0.79 | -0.76 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.16 | 1.78 | 1.57 |
| 2013 | -0.76 | -0.27 | -0.49 |
| 2014 | -0.94 | 0.59 | 0.41 |
| 2015 | -1.26 | 0.47 | 0.25 |
| 2016 | -0.54 | -0.65 | -0.84 |
| 2017 | -0.03 | 0.81 | 0.61 |
| 2018 | -0.71 | 1.15 | 0.97 |
| 2019 | -0.33 | 0.66 | 0.50 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.51 | -0.81 | -0.73 |
