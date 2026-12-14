# dx_ea_reaction_split__h10_z

Later parts of the earnings reaction: the call-window move (SPY-adjusted VWAPs) plus the reaction session's open-to-close return, over 63-session volatility, from the close of the reaction session, linear decay over h sessions [h=10, z].

Family D, catalogue idea EA11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.61 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 86% |
| event IC (scored names only), mean / t-stat | 0.0047 / 1.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.37 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, best half-life | 0.38 |
| **Sharpe, net of 5 bps/side** | **-0.42** |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 6.6% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year | 0.59% / -0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | 0.04 | 0.06 | 0.01 | -0.12 | 0.20 | 0.15 | 0.03 | 0.13 | -0.08 | -0.13 | -0.03 | -0.11 | 0.05 | 0.11 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.21 | 0.53 | -3.35% | 4.57% | 36.3% |
| 2 | -0.88 | 0.52 | -1.98% | 2.89% | 22.9% |
| 5 | -0.67 | 0.52 | -1.23% | 1.93% | 15.3% |
| 10 | -0.46 | 0.53 | -0.70% | 1.26% | 10.0% |
| 20 | -0.42 | 0.38 | -0.57% | 0.83% | 6.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.22 | 0.21 | 0.18 | 0.23 | 0.10 | 0.18 | 0.02 | 0.12 | 0.13 | 0.04 | 0.14 | 0.11 | 0.16 | 0.08 | -0.03 | -0.14 | -0.21 | -0.14 | -0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.17 | -0.86 | -1.62 |
| 2013 | 0.16 | -1.21 | -2.15 |
| 2014 | 0.52 | 1.86 | 0.99 |
| 2015 | -0.44 | 0.33 | -0.40 |
| 2016 | 0.53 | -0.30 | -1.05 |
| 2017 | -0.26 | 0.71 | -0.18 |
| 2018 | 0.26 | 0.65 | -0.16 |
| 2019 | -0.16 | 1.92 | 1.21 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.04 | 0.12 |
