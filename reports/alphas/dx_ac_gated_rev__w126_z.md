# dx_ac_gated_rev__w126_z

Conditioner K19: minus today's industry-relative return x the negative part of its W-session first-order autocorrelation [W=126, z].

Family D, catalogue idea K19; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0058 |
| IC information ratio, annualised | 1.72 |
| IC t-stat (Newey-West, 10 lags) | 4.07 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, best half-life | 0.92 |
| **Sharpe, net of 5 bps/side** | **-0.34** |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -1.37 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 26.4% |
| cost-model cost a year | 6.23% |
| long leg / short leg excess return a year | 1.36% / 1.25% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.25 | 0.02 | -0.10 | -0.04 | 0.10 | -0.39 | -0.44 | -0.16 | -0.12 | 0.12 | 0.19 | 0.16 | 0.18 | -0.08 | 0.40 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.93 | 0.83 | -15.70% | 17.65% | 140.1% |
| 2 | -2.70 | 1.03 | -7.19% | 9.69% | 76.9% |
| 5 | -1.44 | 1.05 | -3.85% | 6.41% | 50.8% |
| 10 | -0.72 | 1.07 | -1.95% | 4.60% | 36.5% |
| 20 | -0.34 | 0.92 | -0.96% | 3.32% | 26.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.58 | 0.04 | -0.02 | 0.07 | -0.20 | 0.08 | 0.07 | -0.07 | 0.03 | -0.00 | 0.02 | 0.10 | -0.03 | -0.10 | -0.05 | 0.18 | 0.16 | 0.16 | -0.19 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.34 | 1.76 | 0.32 |
| 2013 | 0.73 | 1.41 | -0.31 |
| 2014 | 1.21 | -0.19 | -1.40 |
| 2015 | 1.03 | 0.09 | -1.03 |
| 2016 | 0.26 | 1.61 | 0.47 |
| 2017 | 0.13 | 1.03 | -0.24 |
| 2018 | 0.49 | 0.86 | -0.49 |
| 2019 | 0.41 | 1.11 | 0.00 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.68 | 0.66 |
