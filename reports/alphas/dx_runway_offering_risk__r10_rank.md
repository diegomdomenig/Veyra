# dx_runway_offering_risk__r10_rank

Offering risk: minus 1 / cash runway (quarters of trailing free-cash burn covered by cash and short-term investments) x (1 + rank of the 63-session return), for names with runway under r quarters and a shelf (S-3/F-3) filed in the last three years; 0 for 60 sessions after a 424B4/424B5 offering and for everyone else [r=10, rank].

Family D, catalogue idea CA9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0058 |
| IC information ratio, annualised | -0.96 |
| IC t-stat (Newey-West, 10 lags) | -2.93 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, best half-life | 0.51 |
| **Sharpe, net of 5 bps/side** | **0.32** |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 0.95% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year | -1.44% / 2.93% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.08 | -0.12 | 0.08 | 0.03 | -0.09 | -0.02 | 0.02 | -0.11 | 0.04 | -0.01 | -0.00 | 0.36 | 0.06 | -0.06 | 0.16 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.40 | 0.47% | 0.52% | 4.2% |
| 2 | 0.14 | 0.36 | 0.44% | 0.42% | 3.3% |
| 5 | 0.17 | 0.38 | 0.54% | 0.39% | 3.1% |
| 10 | 0.24 | 0.44 | 0.72% | 0.36% | 2.9% |
| 20 | 0.32 | 0.51 | 0.95% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.58 | -0.57 | -0.59 | -0.60 | -0.57 | -0.56 | -0.56 | -0.58 | -0.60 | -0.60 | -0.61 | -0.60 | -0.59 | -0.60 | -0.59 | -0.60 | -0.60 | -0.61 | -0.61 | -0.57 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.13 | 0.56 | 0.33 |
| 2013 | -0.86 | 0.45 | 0.23 |
| 2014 | -0.49 | 1.09 | 0.89 |
| 2015 | -1.06 | 0.72 | 0.48 |
| 2016 | -0.06 | -0.43 | -0.62 |
| 2017 | -0.26 | 0.35 | 0.17 |
| 2018 | -0.50 | 1.33 | 1.14 |
| 2019 | -0.25 | 0.34 | 0.17 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.37 | -0.63 | -0.65 |
