# dx_insider_silence_thru_ea__k10_z

IN3 silence events held through the name's next earnings release and exited k sessions after it (at most 126 sessions) instead of a fixed window (catalogue section 4, interaction 15) [k=10, z].

Family D, catalogue idea IN3x4.15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0059 |
| IC information ratio, annualised | -1.22 |
| IC t-stat (Newey-West, 10 lags) | -3.72 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.22 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, best half-life | 0.77 |
| **Sharpe, net of 5 bps/side** | **0.40** |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.35 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.48% |
| long leg / short leg excess return a year | 2.25% / -0.93% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.06 | 0.00 | 0.01 | 0.02 | 0.06 | -0.01 | 0.06 | 0.10 | -0.04 | -0.08 | -0.19 | -0.01 | -0.19 | 0.06 | 0.07 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.78 | 0.34% | 0.96% | 7.6% |
| 2 | 0.21 | 0.72 | 0.40% | 0.73% | 5.8% |
| 5 | 0.29 | 0.74 | 0.54% | 0.60% | 4.7% |
| 10 | 0.39 | 0.79 | 0.70% | 0.48% | 3.8% |
| 20 | 0.40 | 0.77 | 0.69% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.59 | -0.63 | -0.62 | -0.62 | -0.64 | -0.64 | -0.64 | -0.61 | -0.58 | -0.57 | -0.52 | -0.48 | -0.47 | -0.42 | -0.39 | -0.39 | -0.39 | -0.42 | -0.46 | -0.47 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.20 | 0.65 | 0.34 |
| 2013 | -0.73 | -0.31 | -0.65 |
| 2014 | -0.94 | 2.73 | 2.28 |
| 2015 | -0.52 | 1.72 | 1.31 |
| 2016 | -0.33 | 0.37 | -0.02 |
| 2017 | -0.08 | 0.67 | 0.26 |
| 2018 | -0.90 | 1.48 | 1.11 |
| 2019 | -1.04 | -0.58 | -0.97 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.56 | -0.56 | -0.55 |
