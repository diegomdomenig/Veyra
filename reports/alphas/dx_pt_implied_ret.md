# dx_pt_implied_ret

Target-implied return: mean of each broker's latest price target (at most `age` sessions old, split-adjusted) over the close, minus 1; names without a live target are left out [age=252, rank].

Family D, catalogue idea AN4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0036 |
| IC information ratio, annualised | -0.65 |
| IC t-stat (Newey-West, 10 lags) | -1.63 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, best half-life | -0.12 |
| **Sharpe, net of 5 bps/side** | **-0.41** |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -1.12% |
| daily turnover | 4.4% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year | 0.12% / -0.45% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 93% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.26 | -0.02 | -0.10 | -0.03 | 0.08 | -0.76 | -0.20 | -0.18 | -0.19 | 0.21 | 0.25 | 0.21 | 0.22 | -0.08 | 0.71 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | -0.05 | -1.57% | 1.18% | 9.3% |
| 2 | -0.41 | -0.12 | -1.12% | 0.56% | 4.4% |
| 5 | -0.43 | -0.19 | -1.19% | 0.42% | 3.4% |
| 10 | -0.46 | -0.24 | -1.28% | 0.36% | 2.9% |
| 20 | -0.48 | -0.28 | -1.34% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.36 | -0.46 | -0.48 | -0.52 | -0.55 | -0.56 | -0.58 | -0.60 | -0.63 | -0.63 | -0.64 | -0.64 | -0.66 | -0.66 | -0.66 | -0.64 | -0.63 | -0.66 | -0.67 | -0.69 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.06 | 1.59 | 1.23 |
| 2013 | -0.21 | -0.21 | -0.58 |
| 2014 | -0.42 | -1.11 | -1.46 |
| 2015 | -1.47 | -1.25 | -1.49 |
| 2016 | 0.71 | 1.46 | 1.16 |
| 2017 | -0.35 | -0.70 | -1.02 |
| 2018 | -1.17 | -1.10 | -1.39 |
| 2019 | 0.11 | 0.43 | 0.20 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.74 | -0.09 |
