# dx_onvar_gated_rev__w63_z

Conditioner K5: minus today's industry-relative return x (1 - rank of the overnight variance share over W sessions) [W=63, z].

Family D, catalogue idea K5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 1.91 |
| IC t-stat (Newey-West, 10 lags) | 4.17 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, best half-life | 0.55 |
| **Sharpe, net of 5 bps/side** | **-0.40** |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -1.26 |
| annual return, net of 5 bps | -1.50% |
| daily turnover | 26.3% |
| cost-model cost a year | 6.54% |
| long leg / short leg excess return a year | 0.92% / 1.14% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.33 | 0.06 | -0.14 | -0.08 | 0.13 | -0.45 | -0.52 | -0.17 | -0.12 | 0.14 | 0.28 | 0.13 | 0.24 | -0.11 | 0.56 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.20 | 0.52 | -16.49% | 17.89% | 142.0% |
| 2 | -2.23 | 0.73 | -7.45% | 9.65% | 76.6% |
| 5 | -1.13 | 0.83 | -3.81% | 6.37% | 50.6% |
| 10 | -0.61 | 0.78 | -2.12% | 4.58% | 36.4% |
| 20 | -0.40 | 0.55 | -1.50% | 3.32% | 26.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.09 | 0.05 | 0.11 | -0.08 | 0.04 | 0.12 | 0.16 | 0.03 | -0.02 | 0.03 | 0.06 | 0.08 | 0.07 | -0.19 | -0.04 | 0.11 | 0.20 | -0.16 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.43 | 1.90 | 0.82 |
| 2013 | 0.49 | 1.08 | -0.20 |
| 2014 | 1.12 | -0.96 | -1.81 |
| 2015 | 0.98 | -0.79 | -1.49 |
| 2016 | 0.67 | 2.48 | 1.56 |
| 2017 | 0.62 | 0.55 | -0.56 |
| 2018 | 0.61 | -0.12 | -1.16 |
| 2019 | 0.75 | 1.06 | 0.05 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.76 | 1.11 |
