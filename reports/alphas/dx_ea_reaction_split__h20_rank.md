# dx_ea_reaction_split__h20_rank

Later parts of the earnings reaction: the call-window move (SPY-adjusted VWAPs) plus the reaction session's open-to-close return, over 63-session volatility, from the close of the reaction session, linear decay over h sessions [h=20, rank].

Family D, catalogue idea EA11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.16 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, best half-life | 0.09 |
| **Sharpe, net of 5 bps/side** | **-0.70** |
| Sharpe, net, traded one session later | -0.71 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 5.1% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year | 0.23% / -0.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.08 | 0.04 | 0.07 | -0.01 | -0.13 | 0.21 | 0.10 | 0.05 | 0.14 | -0.07 | -0.12 | -0.03 | -0.09 | 0.04 | 0.10 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.44 | 0.28 | -2.57% | 2.82% | 22.4% |
| 2 | -1.06 | 0.24 | -1.72% | 1.86% | 14.7% |
| 5 | -0.73 | 0.39 | -1.04% | 1.34% | 10.6% |
| 10 | -0.71 | 0.26 | -0.85% | 0.91% | 7.2% |
| 20 | -0.70 | 0.09 | -0.79% | 0.65% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.32 | 0.26 | 0.20 | 0.20 | 0.10 | 0.12 | -0.02 | 0.03 | 0.07 | 0.10 | 0.15 | 0.09 | 0.10 | 0.01 | -0.04 | -0.11 | -0.16 | -0.06 | 0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.10 | -0.90 | -1.67 |
| 2013 | -0.20 | -1.49 | -2.40 |
| 2014 | 0.67 | 1.15 | 0.34 |
| 2015 | 0.52 | 0.08 | -0.68 |
| 2016 | 0.83 | -0.87 | -1.64 |
| 2017 | 0.22 | 0.95 | 0.07 |
| 2018 | 0.29 | 0.60 | -0.23 |
| 2019 | -0.11 | 1.27 | 0.57 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.37 | 0.23 |
