# dx_ea_reaction_split__h5_rank

Later parts of the earnings reaction: the call-window move (SPY-adjusted VWAPs) plus the reaction session's open-to-close return, over 63-session volatility, from the close of the reaction session, linear decay over h sessions [h=5, rank].

Family D, catalogue idea EA11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.62 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, best half-life | 0.25 |
| **Sharpe, net of 5 bps/side** | **-0.80** |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -1.07 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 7.4% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year | 0.49% / -0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.08 | 0.01 | 0.07 | 0.01 | -0.13 | 0.15 | 0.17 | 0.03 | 0.15 | -0.05 | -0.12 | 0.00 | -0.09 | 0.03 | 0.10 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.68 | 0.40 | -5.93% | 7.10% | 56.3% |
| 2 | -1.42 | 0.32 | -3.44% | 3.96% | 31.4% |
| 5 | -1.12 | 0.34 | -1.96% | 2.30% | 18.2% |
| 10 | -0.89 | 0.39 | -1.15% | 1.40% | 11.1% |
| 20 | -0.80 | 0.25 | -0.90% | 0.93% | 7.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | 0.09 | 0.19 | 0.19 | 0.10 | 0.10 | 0.08 | -0.11 | -0.01 | 0.06 | 0.06 | 0.16 | -0.01 | 0.17 | 0.19 | -0.07 | -0.08 | -0.03 | -0.09 | -0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.03 | -0.80 | -1.83 |
| 2013 | 0.46 | -0.93 | -2.15 |
| 2014 | 0.07 | 1.47 | 0.36 |
| 2015 | -0.28 | 0.40 | -0.61 |
| 2016 | -0.45 | -0.56 | -1.55 |
| 2017 | -0.24 | 0.12 | -1.15 |
| 2018 | 0.02 | 0.88 | -0.21 |
| 2019 | -0.47 | 1.44 | 0.53 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.11 | -0.13 |
