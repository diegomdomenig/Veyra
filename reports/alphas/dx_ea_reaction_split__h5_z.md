# dx_ea_reaction_split__h5_z

Later parts of the earnings reaction: the call-window move (SPY-adjusted VWAPs) plus the reaction session's open-to-close return, over 63-session volatility, from the close of the reaction session, linear decay over h sessions [h=5, z].

Family D, catalogue idea EA11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.41 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0084 / 1.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.08 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, best half-life | 0.51 |
| **Sharpe, net of 5 bps/side** | **-0.40** |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 7.6% |
| cost-model cost a year | 1.34% |
| long leg / short leg excess return a year | 0.74% / -0.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | 0.03 | 0.07 | 0.01 | -0.12 | 0.18 | 0.19 | 0.02 | 0.14 | -0.07 | -0.13 | -0.02 | -0.11 | 0.04 | 0.12 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.26 | 0.73 | -4.91% | 7.50% | 59.5% |
| 2 | -1.07 | 0.60 | -2.78% | 4.10% | 32.6% |
| 5 | -0.75 | 0.63 | -1.46% | 2.43% | 19.3% |
| 10 | -0.50 | 0.64 | -0.76% | 1.49% | 11.9% |
| 20 | -0.40 | 0.51 | -0.54% | 0.96% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.22 | 0.22 | 0.18 | 0.14 | 0.07 | 0.04 | -0.18 | -0.08 | 0.07 | 0.02 | 0.08 | -0.07 | 0.20 | 0.11 | -0.02 | 0.01 | 0.09 | 0.01 | -0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.13 | -0.62 | -1.51 |
| 2013 | 0.80 | -0.65 | -1.72 |
| 2014 | 0.22 | 1.93 | 0.93 |
| 2015 | -0.11 | 0.42 | -0.43 |
| 2016 | -0.24 | 0.19 | -0.65 |
| 2017 | 0.09 | 0.50 | -0.52 |
| 2018 | -0.26 | 0.48 | -0.43 |
| 2019 | -0.02 | 1.88 | 1.08 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.05 | 0.05 |
