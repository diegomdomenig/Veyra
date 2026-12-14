# dx_basket_footprint_rev__b126_z

Minus today's excess basket component: (today's 5-minute beta on the sector ETF - its trailing W-session beta) x the ETF's return to 15:30 [beta window=126, z].

Family D, catalogue idea M4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 2.93 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, best half-life | 0.60 |
| **Sharpe, net of 5 bps/side** | **-1.14** |
| Sharpe, net, traded one session later | -1.18 |
| Sharpe, net of the cost model ($100M) | -2.45 |
| annual return, net of 5 bps | -2.23% |
| daily turnover | 25.0% |
| cost-model cost a year | 5.74% |
| long leg / short leg excess return a year | 0.56% / 0.62% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | 0.09 | 0.00 | -0.05 | -0.02 | 0.15 | -0.16 | 0.06 | 0.03 | -0.05 | -0.00 | -0.04 | 0.04 | 0.01 | 0.06 | -1.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.89 | 0.28 | -18.32% | 18.71% | 148.5% |
| 2 | -4.15 | 0.42 | -8.72% | 9.36% | 74.3% |
| 5 | -2.57 | 0.61 | -5.11% | 6.06% | 48.1% |
| 10 | -1.67 | 0.69 | -3.25% | 4.34% | 34.4% |
| 20 | -1.14 | 0.60 | -2.23% | 3.15% | 25.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.01 | 0.03 | -0.00 | 0.16 | 0.09 | -0.01 | 0.05 | -0.15 | -0.02 | 0.01 | 0.12 | 0.19 | 0.11 | 0.03 | 0.11 | 0.01 | 0.06 | 0.07 | -0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.64 | 1.39 | -0.38 |
| 2013 | 0.33 | 1.35 | -0.53 |
| 2014 | 0.53 | -0.16 | -2.20 |
| 2015 | 0.58 | 0.53 | -1.02 |
| 2016 | -0.27 | 0.60 | -0.91 |
| 2017 | 0.06 | -0.25 | -2.32 |
| 2018 | 0.32 | 1.70 | -0.18 |
| 2019 | 0.14 | -0.30 | -1.85 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.40 | 0.25 |
