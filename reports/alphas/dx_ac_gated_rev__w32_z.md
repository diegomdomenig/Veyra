# dx_ac_gated_rev__w32_z

Conditioner K19: minus today's industry-relative return x the negative part of its W-session first-order autocorrelation [W=32, z].

Family D, catalogue idea K19; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0068 |
| IC information ratio, annualised | 2.04 |
| IC t-stat (Newey-West, 10 lags) | 4.75 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, best half-life | 0.91 |
| **Sharpe, net of 5 bps/side** | **-0.26** |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | -0.74% |
| daily turnover | 24.4% |
| cost-model cost a year | 5.78% |
| long leg / short leg excess return a year | 1.62% / 0.94% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.28 | 0.03 | -0.10 | -0.03 | 0.10 | -0.42 | -0.46 | -0.18 | -0.13 | 0.12 | 0.22 | 0.13 | 0.20 | -0.09 | 0.44 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.50 | 1.13 | -15.02% | 17.86% | 141.8% |
| 2 | -2.26 | 1.32 | -6.18% | 9.55% | 75.8% |
| 5 | -1.04 | 1.32 | -2.84% | 6.17% | 49.0% |
| 10 | -0.48 | 1.19 | -1.32% | 4.35% | 34.5% |
| 20 | -0.26 | 0.91 | -0.74% | 3.07% | 24.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.68 | 0.11 | -0.04 | -0.03 | 0.04 | 0.10 | 0.16 | 0.00 | -0.04 | 0.01 | 0.02 | 0.11 | 0.05 | -0.11 | 0.00 | 0.12 | 0.25 | 0.28 | -0.30 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.53 | 2.54 | 1.28 |
| 2013 | 0.72 | 0.70 | -0.90 |
| 2014 | 1.60 | 0.37 | -0.79 |
| 2015 | 1.25 | 0.06 | -0.92 |
| 2016 | 0.18 | 1.48 | 0.42 |
| 2017 | 0.12 | 0.42 | -0.77 |
| 2018 | 0.73 | 0.93 | -0.41 |
| 2019 | 0.34 | 1.03 | -0.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.78 | 0.85 |
