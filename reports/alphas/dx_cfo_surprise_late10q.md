# dx_cfo_surprise_late10q

EA15 (seasonal CFO surprise over its own std, from the session the 10-Q/10-K value is available, held h) kept only when the earnings release came more than 3 sessions earlier, i.e. the cash-flow statement is new information (catalogue section 4, interaction 5) [h=40, rank].

Family D, catalogue idea EA15x4.5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.16 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 74% |
| event IC (scored names only), mean / t-stat | 0.0091 / 4.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.26 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, best half-life | 0.18 |
| **Sharpe, net of 5 bps/side** | **-0.38** |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 3.8% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | 0.99% / -0.75% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | 0.02 | 0.01 | 0.01 | 0.02 | 0.28 | 0.03 | 0.16 | -0.02 | -0.16 | -0.16 | -0.05 | -0.16 | 0.15 | 0.12 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.89 | 0.45 | -1.28% | 1.68% | 13.3% |
| 2 | -0.83 | 0.13 | -1.17% | 1.10% | 8.7% |
| 5 | -0.82 | -0.02 | -1.10% | 0.83% | 6.5% |
| 10 | -0.64 | 0.03 | -0.83% | 0.62% | 4.9% |
| 20 | -0.38 | 0.18 | -0.49% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.07 | -0.09 | -0.13 | -0.11 | -0.19 | -0.21 | -0.18 | -0.18 | -0.19 | -0.16 | -0.14 | -0.07 | -0.14 | -0.18 | -0.25 | -0.24 | -0.25 | -0.30 | -0.29 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.28 | 0.73 | 0.18 |
| 2013 | -0.60 | -3.78 | -4.43 |
| 2014 | -0.18 | 1.42 | 0.83 |
| 2015 | 0.44 | 1.99 | 1.46 |
| 2016 | 0.62 | -0.44 | -0.97 |
| 2017 | -0.40 | 0.85 | 0.28 |
| 2018 | 0.02 | 0.24 | -0.29 |
| 2019 | -0.33 | -0.15 | -0.73 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.17 | 0.05 |
