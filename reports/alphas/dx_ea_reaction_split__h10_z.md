# dx_ea_reaction_split__h10_z

Later parts of the earnings reaction: the call-window move (SPY-adjusted VWAPs) plus the reaction session's open-to-close return, over 63-session volatility, from the close of the reaction session, linear decay over h sessions [h=10, z].

Family D, catalogue idea EA11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, best half-life | 0.62 |
| **Sharpe, net of 5 bps/side** | **-0.15** |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 6.2% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year | 0.73% / 0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.08 | 0.05 | 0.06 | -0.00 | -0.13 | 0.21 | 0.15 | 0.02 | 0.13 | -0.07 | -0.12 | -0.03 | -0.09 | 0.06 | 0.12 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.41 | 0.63 | -3.42% | 4.73% | 37.6% |
| 2 | -0.83 | 0.55 | -1.80% | 2.74% | 21.7% |
| 5 | -0.39 | 0.77 | -0.69% | 1.80% | 14.3% |
| 10 | -0.15 | 0.82 | -0.22% | 1.17% | 9.3% |
| 20 | -0.15 | 0.62 | -0.20% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.17 | 0.21 | 0.18 | 0.08 | 0.13 | 0.12 | 0.13 | 0.32 | 0.20 | 0.12 | 0.16 | 0.01 | 0.04 | -0.06 | -0.13 | -0.26 | -0.38 | -0.18 | -0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.12 | -0.06 | -0.81 |
| 2013 | 0.02 | -1.41 | -2.32 |
| 2014 | 0.49 | 1.75 | 0.92 |
| 2015 | 0.21 | 0.62 | -0.09 |
| 2016 | 0.09 | 0.21 | -0.54 |
| 2017 | -0.44 | 1.11 | 0.27 |
| 2018 | 0.11 | 0.75 | -0.03 |
| 2019 | 0.08 | 1.73 | 1.06 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.04 | 0.19 |
