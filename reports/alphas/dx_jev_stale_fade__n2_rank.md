# dx_jev_stale_fade__n2_rank

Fade stale-news moves: minus the market-model residual on sessions with at least n articles known and fewer than half of them new information by Jev's novelty answer (all-stale sessions with 3+ articles, the catalogue's rule, are too rare: 0.2 a day) [n=2, rank].

Family D, catalogue idea NW3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.27 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, best half-life | 0.41 |
| **Sharpe, net of 5 bps/side** | **-0.21** |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 12.0% |
| cost-model cost a year | 3.19% |
| long leg / short leg excess return a year | -0.15% / 1.33% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | 0.02 | 0.03 | -0.02 | 0.02 | -0.06 | -0.05 | -0.01 | -0.00 | 0.05 | 0.05 | -0.00 | 0.02 | 0.02 | 0.02 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.02 | 0.17 | -17.19% | 18.40% | 146.0% |
| 2 | -1.05 | 0.26 | -6.05% | 7.27% | 57.7% |
| 5 | -0.59 | 0.39 | -2.51% | 3.91% | 31.0% |
| 10 | -0.34 | 0.45 | -1.13% | 2.40% | 19.0% |
| 20 | -0.21 | 0.41 | -0.60% | 1.51% | 12.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | 0.41 | -0.38 | -0.12 | 0.26 | -0.18 | -0.33 | 0.03 | -0.17 | -0.05 | -0.07 | -0.06 | -0.19 | 0.32 | -0.37 | -0.30 | -0.07 | 0.14 | -0.02 | -0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.19 | -1.47 | -2.22 |
| 2013 | -0.11 | 1.55 | 0.94 |
| 2014 | 0.38 | 1.49 | 0.80 |
| 2015 | -0.24 | -0.44 | -1.10 |
| 2016 | 1.24 | 2.03 | 1.51 |
| 2017 | -0.88 | 1.16 | 0.54 |
| 2018 | 0.28 | -1.19 | -1.73 |
| 2019 | -1.09 | 0.05 | -0.56 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.12 | -0.13 |
