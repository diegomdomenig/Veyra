# dx_acq_vs_organic_growth__lag126_z

Minus acquired growth: change in goodwill + intangibles over `lag` sessions over total assets `lag` sessions ago (the acquisition leg of the asset-growth split) [lag=126, z].

Family D, catalogue idea EV4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.36 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, best half-life | 0.30 |
| **Sharpe, net of 5 bps/side** | **-0.10** |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year | 0.66% / -0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | 0.01 | -0.05 | 0.02 | -0.01 | -0.08 | -0.25 | 0.03 | -0.27 | 0.07 | 0.12 | 0.12 | 0.08 | 0.09 | -0.18 | 0.14 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.30 | -0.22% | 0.60% | 4.8% |
| 2 | -0.13 | 0.20 | -0.27% | 0.45% | 3.6% |
| 5 | -0.14 | 0.17 | -0.29% | 0.40% | 3.2% |
| 10 | -0.14 | 0.15 | -0.30% | 0.36% | 2.9% |
| 20 | -0.14 | 0.13 | -0.30% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.18 | 0.16 | 0.18 | 0.15 | 0.13 | 0.14 | 0.12 | 0.15 | 0.14 | 0.12 | 0.11 | 0.11 | 0.14 | 0.11 | 0.12 | 0.11 | 0.12 | 0.10 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.31 | 1.10 | 0.71 |
| 2013 | -0.11 | 0.29 | -0.18 |
| 2014 | -0.35 | -1.08 | -1.53 |
| 2015 | 0.40 | 1.15 | 0.84 |
| 2016 | 0.03 | 1.37 | 0.97 |
| 2017 | 0.80 | -0.21 | -0.65 |
| 2018 | 0.28 | -0.44 | -0.85 |
| 2019 | 0.59 | -0.19 | -0.59 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.27 | 0.20 |
