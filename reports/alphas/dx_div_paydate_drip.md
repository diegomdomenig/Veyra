# dx_div_paydate_drip

Dividend pay date: yield, long at the close before the pay date, short for the 5 sessions after it (pay date used from the session after the declaration) [k=5, rank].

Family D, catalogue idea F11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.41 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0022 / 0.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, best half-life | 0.18 |
| **Sharpe, net of 5 bps/side** | **-0.97** |
| Sharpe, net, traded one session later | -1.01 |
| Sharpe, net of the cost model ($100M) | -1.16 |
| annual return, net of 5 bps | -1.46% |
| daily turnover | 11.7% |
| cost-model cost a year | 1.77% |
| long leg / short leg excess return a year | 0.03% / 0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | 0.20 | -0.08 | 0.10 | 0.18 | 0.42 | -0.02 | 0.33 | -0.10 | -0.49 | -0.23 | -0.27 | -0.30 | 0.19 | 0.47 | -1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.77 | 0.58 | -8.87% | 9.68% | 76.9% |
| 2 | -3.29 | 0.27 | -4.95% | 5.11% | 40.5% |
| 5 | -2.27 | 0.23 | -3.05% | 3.11% | 24.7% |
| 10 | -1.52 | 0.24 | -2.06% | 2.13% | 16.9% |
| 20 | -0.97 | 0.18 | -1.46% | 1.48% | 11.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.20 | 0.33 | 0.18 | 0.38 | 0.22 | 0.33 | 0.09 | -0.05 | 0.14 | 0.04 | 0.24 | 0.21 | 0.20 | -0.02 | 0.14 | 0.30 | -0.01 | -0.01 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.21 | 0.40 | -0.97 |
| 2013 | 0.40 | 1.05 | -0.28 |
| 2014 | 0.96 | 0.47 | -1.09 |
| 2015 | -0.13 | 1.28 | 0.20 |
| 2016 | 0.18 | -3.26 | -4.20 |
| 2017 | -0.17 | 1.22 | -0.04 |
| 2018 | -0.42 | 0.85 | -0.19 |
| 2019 | -0.37 | 0.41 | -0.61 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.17 | -0.08 |
