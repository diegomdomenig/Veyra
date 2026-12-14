# dx_div_paydate_drip__k10_z

Dividend pay date: yield, long at the close before the pay date, short for the 10 sessions after it (pay date used from the session after the declaration) [k=10, z].

Family D, catalogue idea F11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.55 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0019 / 0.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.19 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, best half-life | 0.16 |
| **Sharpe, net of 5 bps/side** | **-0.60** |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -1.07% |
| daily turnover | 8.7% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year | 0.06% / 0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | 0.22 | -0.03 | 0.08 | 0.14 | 0.48 | -0.03 | 0.37 | -0.08 | -0.56 | -0.23 | -0.28 | -0.28 | 0.20 | 0.57 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.12 | 0.43 | -4.77% | 5.17% | 41.0% |
| 2 | -1.98 | 0.10 | -2.97% | 2.87% | 22.8% |
| 5 | -1.38 | 0.17 | -2.07% | 2.07% | 16.4% |
| 10 | -0.93 | 0.20 | -1.48% | 1.55% | 12.3% |
| 20 | -0.60 | 0.16 | -1.07% | 1.10% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.25 | 0.24 | 0.08 | 0.34 | 0.22 | 0.18 | 0.09 | 0.02 | 0.12 | 0.16 | 0.28 | 0.33 | 0.27 | 0.19 | 0.15 | 0.35 | 0.20 | 0.25 | 0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.61 | 0.50 | -0.45 |
| 2013 | 0.24 | 0.84 | -0.18 |
| 2014 | 1.08 | 0.69 | -0.42 |
| 2015 | 0.32 | 1.41 | 0.75 |
| 2016 | 0.48 | -3.44 | -4.08 |
| 2017 | 0.11 | 1.58 | 0.72 |
| 2018 | -0.34 | 0.69 | -0.01 |
| 2019 | -0.12 | 0.16 | -0.47 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.21 | 0.37 |
