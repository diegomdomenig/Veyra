# rev_resid_5d.vol

Minus the 5-session industry-relative return over its 63-session volatility.

Family A, catalogue idea A5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 2.83 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, best half-life | 0.77 |
| **Sharpe, net of 5 bps/side** | **-0.01** |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 13.2% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year | 1.23% / 0.67% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.29 | -0.01 | -0.14 | -0.02 | 0.13 | -0.53 | -0.37 | -0.20 | -0.14 | 0.18 | 0.26 | 0.19 | 0.22 | -0.10 | 0.51 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.06 | 0.91 | -5.93% | 7.44% | 59.0% |
| 2 | -1.13 | 1.10 | -2.23% | 4.14% | 32.9% |
| 5 | -0.39 | 1.18 | -0.80% | 2.97% | 23.5% |
| 10 | -0.07 | 1.05 | -0.15% | 2.23% | 17.7% |
| 20 | -0.01 | 0.77 | -0.01% | 1.66% | 13.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.13 | 0.19 | 0.23 | 0.25 | 0.25 | 0.20 | 0.20 | 0.16 | 0.09 | 0.02 | -0.08 | -0.05 | -0.03 | -0.09 | 0.07 | 0.18 | 0.03 | -0.12 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.49 | 2.43 | 1.57 |
| 2013 | 0.79 | 2.08 | 0.98 |
| 2014 | 0.72 | -0.27 | -1.05 |
| 2015 | 0.74 | -1.29 | -1.91 |
| 2016 | 0.12 | 1.89 | 1.07 |
| 2017 | 0.68 | 0.24 | -0.60 |
| 2018 | 0.58 | 0.05 | -0.64 |
| 2019 | -0.14 | 1.88 | 1.18 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.31 | 0.81 |
