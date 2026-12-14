# dx_basket_footprint_rev__b21_rank

Minus today's excess basket component: (today's 5-minute beta on the sector ETF - its trailing W-session beta) x the ETF's return to 15:30 [beta window=21, rank].

Family D, catalogue idea M4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 2.64 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, best half-life | 0.32 |
| **Sharpe, net of 5 bps/side** | **-2.07** |
| Sharpe, net, traded one session later | -2.12 |
| Sharpe, net of the cost model ($100M) | -3.38 |
| annual return, net of 5 bps | -3.28% |
| daily turnover | 28.1% |
| cost-model cost a year | 5.63% |
| long leg / short leg excess return a year | 0.25% / 0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | 0.05 | 0.03 | -0.01 | -0.01 | 0.20 | -0.08 | 0.11 | 0.04 | -0.06 | -0.00 | -0.10 | 0.04 | 0.01 | 0.07 | -2.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.25 | 0.41 | -16.59% | 16.94% | 134.5% |
| 2 | -6.29 | 0.33 | -9.70% | 9.95% | 79.0% |
| 5 | -4.17 | 0.38 | -6.41% | 6.74% | 53.5% |
| 10 | -2.91 | 0.42 | -4.49% | 4.89% | 38.8% |
| 20 | -2.07 | 0.32 | -3.28% | 3.54% | 28.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.01 | 0.07 | -0.05 | 0.12 | 0.07 | 0.04 | 0.06 | -0.11 | -0.07 | 0.07 | 0.11 | 0.19 | 0.07 | -0.00 | 0.02 | 0.15 | 0.03 | 0.04 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.35 | 1.12 | -1.22 |
| 2013 | 0.22 | 1.17 | -1.52 |
| 2014 | 0.31 | 0.29 | -2.70 |
| 2015 | 0.44 | 0.44 | -1.71 |
| 2016 | 0.27 | 0.61 | -1.62 |
| 2017 | 0.07 | -1.45 | -4.27 |
| 2018 | 0.11 | 0.97 | -1.54 |
| 2019 | 0.13 | -0.55 | -2.47 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.37 | 0.18 |
