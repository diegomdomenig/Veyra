# dx_ea_winner_runup__top2.5_rank

Past winners around earnings: for the top `top`% by 12-month return, +1 in the 5 sessions before the expected release date, -1 in the 5 sessions from the release [top=2.5, rank].

Family D, catalogue idea EA9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.20 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, best half-life | -0.03 |
| **Sharpe, net of 5 bps/side** | **-0.47** |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -1.75 |
| annual return, net of 5 bps | -4.43% |
| daily turnover | 30.9% |
| cost-model cost a year | 16.06% |
| long leg / short leg excess return a year | -1.09% / 0.75% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | -0.05 | 0.01 | 0.04 | -0.01 | -0.11 | 0.03 | -0.04 | -0.02 | 0.00 | 0.01 | 0.08 | 0.03 | -0.04 | 0.02 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.09 | -5.68% | 6.24% | 49.5% |
| 2 | -0.47 | -0.03 | -4.43% | 3.89% | 30.9% |
| 5 | -0.49 | -0.13 | -4.10% | 2.76% | 21.9% |
| 10 | -0.49 | -0.18 | -3.66% | 2.08% | 16.5% |
| 20 | -0.49 | -0.22 | -3.32% | 1.60% | 12.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.30 | -0.15 | -0.04 | -0.10 | -0.00 | -0.16 | -0.25 | -0.06 | -0.07 | 0.16 | -0.06 | 0.01 | -0.04 | 0.27 | -0.12 | -0.14 | -0.27 | -0.26 | -0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.86 | 0.02 | -0.40 |
| 2013 | 0.24 | -0.53 | -1.16 |
| 2014 | -0.72 | 0.40 | -0.14 |
| 2015 | -0.45 | -0.12 | -0.44 |
| 2016 | 2.55 | 0.88 | 0.26 |
| 2017 | 0.12 | 0.41 | 0.02 |
| 2018 | -0.75 | -1.03 | -1.48 |
| 2019 | -0.58 | -0.19 | -0.55 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.09 | -0.23 |
