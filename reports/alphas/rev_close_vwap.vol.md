# rev_close_vwap.vol

Minus log(close / VWAP) today.

Family A, catalogue idea A8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0108 |
| IC information ratio, annualised | 2.78 |
| IC t-stat (Newey-West, 10 lags) | 6.75 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 4.87 |
| Sharpe, gross, best half-life | 2.56 |
| **Sharpe, net of 5 bps/side** | **-0.02** |
| Sharpe, net, traded one session later | -1.72 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 34.9% |
| cost-model cost a year | 5.67% |
| long leg / short leg excess return a year | 2.59% / 2.03% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.23 | 0.05 | -0.08 | -0.04 | 0.10 | -0.32 | -0.46 | -0.16 | -0.11 | 0.10 | 0.17 | 0.12 | 0.17 | -0.06 | 0.35 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.42 | 4.87 | -8.18% | 16.95% | 134.6% |
| 2 | -0.97 | 4.46 | -1.76% | 9.57% | 76.0% |
| 5 | -0.17 | 3.55 | -0.30% | 6.26% | 49.7% |
| 10 | -0.02 | 2.56 | -0.03% | 4.40% | 34.9% |
| 20 | -0.08 | 1.62 | -0.16% | 3.06% | 24.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.08 | 0.14 | 0.12 | 0.11 | -0.18 | 0.04 | 0.15 | -0.05 | 0.11 | -0.07 | -0.04 | 0.27 | 0.02 | 0.03 | -0.05 | -0.01 | -0.08 | 0.04 | 0.02 | 0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.56 | 3.64 | 0.75 |
| 2013 | 1.05 | 4.45 | 1.12 |
| 2014 | 1.32 | 0.84 | -1.59 |
| 2015 | 1.11 | 2.28 | 0.03 |
| 2016 | 1.08 | 2.53 | 0.10 |
| 2017 | 0.70 | 2.06 | -0.80 |
| 2018 | 1.33 | 1.26 | -1.09 |
| 2019 | 1.50 | 4.24 | 1.69 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.76 | 1.99 |
