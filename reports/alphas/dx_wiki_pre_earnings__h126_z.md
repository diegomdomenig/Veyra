# dx_wiki_pre_earnings__h126_z

Low-attention earnings surprise: rank of the 8-K EPS surprise x (1 - rank of abnormal Wikipedia views in the 5 sessions before the reaction day), held h sessions [h=126, z].

Family D, catalogue idea AT2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.95 |
| IC t-stat (Newey-West, 10 lags) | 5.45 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, best half-life | 0.10 |
| **Sharpe, net of 5 bps/side** | **-0.33** |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | 0.50% / -0.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.13 | 0.03 | 0.02 | 0.04 | -0.01 | 0.45 | 0.04 | 0.22 | 0.06 | -0.17 | -0.19 | -0.01 | -0.14 | 0.21 | 0.27 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.21 | -0.57% | 0.62% | 4.9% |
| 2 | -0.39 | 0.14 | -0.54% | 0.48% | 3.8% |
| 5 | -0.40 | 0.08 | -0.57% | 0.43% | 3.5% |
| 10 | -0.38 | 0.08 | -0.54% | 0.40% | 3.2% |
| 20 | -0.33 | 0.10 | -0.47% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.44 | 0.42 | 0.42 | 0.39 | 0.40 | 0.39 | 0.38 | 0.36 | 0.34 | 0.36 | 0.39 | 0.38 | 0.34 | 0.34 | 0.32 | 0.32 | 0.32 | 0.31 | 0.31 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.79 | 0.30 | -0.12 |
| 2013 | 0.29 | -1.84 | -2.32 |
| 2014 | 0.30 | -0.24 | -0.74 |
| 2015 | 1.20 | 1.29 | 0.91 |
| 2016 | 0.18 | 0.28 | -0.11 |
| 2017 | 0.78 | 1.08 | 0.66 |
| 2018 | 0.34 | -0.10 | -0.53 |
| 2019 | 0.11 | -0.43 | -0.84 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.54 | 0.71 |
