# dx_ac_gated_rev

Conditioner K19: minus today's industry-relative return x the negative part of its W-session first-order autocorrelation [W=63, rank].

Family D, catalogue idea K19; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 2.09 |
| IC t-stat (Newey-West, 10 lags) | 4.53 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, best half-life | 0.98 |
| **Sharpe, net of 5 bps/side** | **-0.73** |
| Sharpe, net, traded one session later | -0.86 |
| Sharpe, net of the cost model ($100M) | -1.61 |
| annual return, net of 5 bps | -1.70% |
| daily turnover | 29.5% |
| cost-model cost a year | 5.75% |
| long leg / short leg excess return a year | 1.36% / 0.91% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.25 | 0.05 | -0.10 | -0.03 | 0.12 | -0.42 | -0.45 | -0.15 | -0.14 | 0.10 | 0.19 | 0.13 | 0.18 | -0.07 | 0.43 | -1.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.68 | 0.98 | -13.62% | 15.11% | 119.9% |
| 2 | -3.69 | 1.40 | -7.68% | 10.35% | 82.2% |
| 5 | -2.00 | 1.46 | -4.28% | 7.14% | 56.7% |
| 10 | -1.13 | 1.35 | -2.48% | 5.19% | 41.2% |
| 20 | -0.73 | 0.98 | -1.70% | 3.72% | 29.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.10 | 0.07 | 0.05 | -0.06 | 0.11 | 0.20 | 0.04 | -0.05 | -0.13 | 0.03 | 0.06 | 0.11 | 0.04 | -0.14 | -0.00 | 0.14 | 0.19 | -0.09 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.29 | 2.77 | 0.93 |
| 2013 | 0.69 | 1.41 | -0.99 |
| 2014 | 0.93 | -0.24 | -1.92 |
| 2015 | 1.11 | 0.24 | -1.16 |
| 2016 | 0.44 | 1.26 | -0.46 |
| 2017 | 0.34 | 1.09 | -0.74 |
| 2018 | 0.62 | 0.20 | -1.47 |
| 2019 | 0.50 | 1.58 | -0.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.82 | 0.76 |
