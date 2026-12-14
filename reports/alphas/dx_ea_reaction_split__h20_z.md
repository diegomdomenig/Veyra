# dx_ea_reaction_split__h20_z

Later parts of the earnings reaction: the call-window move (SPY-adjusted VWAPs) plus the reaction session's open-to-close return, over 63-session volatility, from the close of the reaction session, linear decay over h sessions [h=20, z].

Family D, catalogue idea EA11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.07 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 72% |
| event IC (scored names only), mean / t-stat | 0.0016 / 0.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, best half-life | 0.46 |
| **Sharpe, net of 5 bps/side** | **-0.38** |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 7.9% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year | 0.60% / 0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.06 | 0.03 | 0.05 | 0.01 | -0.12 | 0.15 | 0.12 | 0.02 | 0.11 | -0.06 | -0.11 | -0.02 | -0.10 | 0.04 | 0.08 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.03 | 0.40 | -2.17% | 2.76% | 21.9% |
| 2 | -0.77 | 0.38 | -1.43% | 1.90% | 15.0% |
| 5 | -0.47 | 0.53 | -0.78% | 1.42% | 11.2% |
| 10 | -0.38 | 0.46 | -0.57% | 1.00% | 7.9% |
| 20 | -0.42 | 0.26 | -0.58% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.30 | 0.25 | 0.24 | 0.22 | 0.13 | 0.16 | 0.02 | 0.06 | 0.07 | 0.06 | 0.11 | 0.01 | 0.06 | 0.06 | 0.03 | -0.00 | -0.04 | 0.05 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.15 | -0.67 | -1.43 |
| 2013 | -0.12 | -0.93 | -1.90 |
| 2014 | 0.82 | 2.34 | 1.42 |
| 2015 | 0.06 | 0.47 | -0.29 |
| 2016 | 0.72 | -0.11 | -0.90 |
| 2017 | 0.31 | 0.70 | -0.33 |
| 2018 | 0.55 | 0.55 | -0.33 |
| 2019 | -0.20 | 1.54 | 0.77 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.29 | 0.28 |
