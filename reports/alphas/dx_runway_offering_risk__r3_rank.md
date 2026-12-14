# dx_runway_offering_risk__r3_rank

Offering risk: minus 1 / cash runway (quarters of trailing free-cash burn covered by cash and short-term investments) x (1 + rank of the 63-session return), for names with runway under r quarters and a shelf (S-3/F-3) filed in the last three years; 0 for 60 sessions after a 424B4/424B5 offering and for everyone else [r=3, rank].

Family D, catalogue idea CA9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0058 |
| IC information ratio, annualised | -0.92 |
| IC t-stat (Newey-West, 10 lags) | -2.62 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, best half-life | 0.56 |
| **Sharpe, net of 5 bps/side** | **0.37** |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 1.19% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year | -1.62% / 3.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.09 | -0.06 | 0.04 | -0.01 | -0.01 | 0.06 | 0.03 | -0.02 | 0.01 | -0.04 | -0.04 | 0.15 | -0.02 | -0.04 | 0.04 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.34 | 0.33% | 0.56% | 4.4% |
| 2 | 0.14 | 0.34 | 0.46% | 0.44% | 3.5% |
| 5 | 0.21 | 0.41 | 0.69% | 0.40% | 3.2% |
| 10 | 0.31 | 0.50 | 1.01% | 0.37% | 3.0% |
| 20 | 0.37 | 0.56 | 1.19% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.58 | -0.60 | -0.63 | -0.65 | -0.64 | -0.65 | -0.65 | -0.65 | -0.68 | -0.72 | -0.70 | -0.69 | -0.70 | -0.69 | -0.71 | -0.70 | -0.72 | -0.71 | -0.69 | -0.65 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.81 | 2.91 | 2.72 |
| 2013 | -0.59 | -0.63 | -0.82 |
| 2014 | -0.98 | 0.15 | -0.03 |
| 2015 | -0.93 | 0.33 | 0.12 |
| 2016 | -0.23 | -0.13 | -0.32 |
| 2017 | -0.16 | 0.64 | 0.46 |
| 2018 | -0.67 | 1.25 | 1.07 |
| 2019 | -0.29 | 0.15 | -0.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.40 | -0.62 | -0.53 |
