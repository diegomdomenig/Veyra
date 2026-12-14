# dx_hf_crowding_unwind

Crowding unwind: minus fast-active (high-turnover, <= 500 positions) 13F holdings over 21-session dollar volume x holders' negative 10-session book-return z, on high-VIX sessions only [w=10, rank].

Family D, catalogue idea O12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 2.43 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 80% |
| event IC (scored names only), mean / t-stat | 0.0038 / 1.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.97 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, best half-life | 0.89 |
| **Sharpe, net of 5 bps/side** | **0.23** |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 18.3% |
| cost-model cost a year | 4.88% |
| long leg / short leg excess return a year | 2.22% / 1.26% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.07 | -0.05 | 0.05 | 0.01 | -0.08 | -0.02 | 0.13 | -0.01 | 0.02 | 0.05 | -0.03 | 0.03 | -0.03 | -0.05 | 0.03 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.35 | 1.07 | -1.98% | 3.44% | 27.3% |
| 2 | 0.23 | 0.89 | 0.90% | 2.30% | 18.3% |
| 5 | -0.13 | 0.59 | -0.32% | 1.56% | 12.4% |
| 10 | 0.07 | 0.76 | 0.15% | 1.15% | 9.2% |
| 20 | 0.22 | 0.81 | 0.42% | 0.87% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.36 | 0.21 | 0.22 | 0.29 | 0.16 | 0.16 | -0.05 | 0.22 | 0.34 | 0.27 | 0.28 | 0.22 | 0.44 | 0.36 | 0.17 | 0.15 | 0.10 | -0.06 | -0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.53 | 0.09 | -0.40 |
| 2013 | 0.03 | 0.36 | -0.23 |
| 2014 | 1.17 | 1.40 | 0.56 |
| 2015 | 0.25 | 1.49 | 0.37 |
| 2016 | 0.59 | 1.17 | 0.74 |
| 2017 | 0.36 | 0.39 | -0.15 |
| 2018 | 0.50 | 1.01 | -0.49 |
| 2019 | 0.59 | 1.74 | 1.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.57 | 0.42 |
