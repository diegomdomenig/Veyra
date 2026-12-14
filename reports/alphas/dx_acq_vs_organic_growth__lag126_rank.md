# dx_acq_vs_organic_growth__lag126_rank

Minus acquired growth: change in goodwill + intangibles over `lag` sessions over total assets `lag` sessions ago (the acquisition leg of the asset-growth split) [lag=126, rank].

Family D, catalogue idea EV4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.33 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, best half-life | 0.47 |
| **Sharpe, net of 5 bps/side** | **0.05** |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.37% |
| long leg / short leg excess return a year | 1.00% / -0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.01 | -0.08 | 0.06 | -0.01 | -0.06 | -0.28 | 0.03 | -0.34 | 0.04 | 0.14 | 0.16 | 0.11 | 0.19 | -0.14 | 0.18 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.54 | -0.05% | 0.49% | 3.9% |
| 2 | -0.03 | 0.47 | -0.04% | 0.38% | 3.0% |
| 5 | -0.02 | 0.45 | -0.03% | 0.35% | 2.8% |
| 10 | -0.00 | 0.44 | -0.00% | 0.32% | 2.6% |
| 20 | 0.05 | 0.47 | 0.06% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.08 | 0.08 | 0.07 | 0.07 | 0.07 | 0.06 | 0.06 | 0.06 | 0.07 | 0.08 | 0.08 | 0.09 | 0.07 | 0.06 | 0.06 | 0.07 | 0.07 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.17 | -0.32 | -0.73 |
| 2013 | 0.24 | 1.98 | 1.48 |
| 2014 | -0.06 | -0.20 | -0.65 |
| 2015 | -0.06 | 0.44 | 0.06 |
| 2016 | 0.57 | 2.22 | 1.78 |
| 2017 | 0.15 | -0.70 | -1.20 |
| 2018 | 0.14 | 0.25 | -0.16 |
| 2019 | 0.00 | 0.18 | -0.17 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.07 | 0.16 |
