# dx_basket_footprint_rev__b126_rank

Minus today's excess basket component: (today's 5-minute beta on the sector ETF - its trailing W-session beta) x the ETF's return to 15:30 [beta window=126, rank].

Family D, catalogue idea M4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 3.16 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, best half-life | 0.77 |
| **Sharpe, net of 5 bps/side** | **-1.61** |
| Sharpe, net, traded one session later | -1.76 |
| Sharpe, net of the cost model ($100M) | -2.84 |
| annual return, net of 5 bps | -2.58% |
| daily turnover | 28.4% |
| cost-model cost a year | 5.58% |
| long leg / short leg excess return a year | 0.71% / 0.54% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.00 | 0.08 | 0.02 | -0.05 | -0.02 | 0.18 | -0.12 | 0.08 | 0.05 | -0.08 | -0.02 | -0.07 | 0.02 | 0.03 | 0.07 | -1.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.38 | 0.66 | -16.19% | 16.97% | 134.7% |
| 2 | -5.74 | 0.64 | -9.20% | 9.97% | 79.1% |
| 5 | -3.65 | 0.78 | -5.77% | 6.76% | 53.7% |
| 10 | -2.41 | 0.87 | -3.80% | 4.92% | 39.0% |
| 20 | -1.61 | 0.77 | -2.58% | 3.58% | 28.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.02 | 0.04 | 0.03 | 0.13 | 0.16 | -0.00 | 0.10 | -0.08 | -0.06 | 0.03 | 0.19 | 0.14 | 0.07 | 0.06 | 0.12 | 0.05 | 0.05 | 0.11 | -0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.57 | 1.58 | -0.81 |
| 2013 | 0.40 | 1.15 | -1.45 |
| 2014 | 0.29 | -0.04 | -2.98 |
| 2015 | 0.64 | 1.09 | -1.01 |
| 2016 | -0.04 | 0.51 | -1.59 |
| 2017 | 0.18 | 0.02 | -2.81 |
| 2018 | 0.38 | 1.77 | -0.63 |
| 2019 | 0.12 | 0.01 | -2.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.47 | 0.26 |
