# dx_ea_cons_surprise__h80_rank

Consensus EPS surprise (Benzinga actual - estimate, release share basis) over the close before the release, from the release's known session, linear decay over h sessions [h=80, rank].

Family D, catalogue idea EA1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 2.20 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, best half-life | 0.41 |
| **Sharpe, net of 5 bps/side** | **-0.14** |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year | -0.00% / 0.71% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.12 | -0.01 | 0.04 | 0.09 | 0.02 | 0.13 | 0.07 | 0.01 | 0.03 | -0.09 | -0.02 | -0.02 | -0.03 | 0.02 | 0.05 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.41 | -0.23% | 0.69% | 5.4% |
| 2 | -0.26 | 0.21 | -0.43% | 0.53% | 4.2% |
| 5 | -0.40 | 0.03 | -0.67% | 0.47% | 3.7% |
| 10 | -0.50 | -0.09 | -0.82% | 0.43% | 3.4% |
| 20 | -0.47 | -0.09 | -0.79% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.16 | 0.17 | 0.19 | 0.21 | 0.18 | 0.19 | 0.14 | 0.16 | 0.16 | 0.17 | 0.15 | 0.15 | 0.13 | 0.15 | 0.13 | 0.15 | 0.13 | 0.11 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.35 | 0.65 | 0.28 |
| 2013 | 0.43 | 1.33 | 0.56 |
| 2014 | 0.45 | 1.10 | 0.41 |
| 2015 | 0.98 | 2.74 | 2.12 |
| 2016 | 0.25 | -0.41 | -1.07 |
| 2017 | 0.31 | -0.57 | -1.27 |
| 2018 | 0.12 | 0.28 | -0.41 |
| 2019 | -0.49 | -1.87 | -2.53 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.32 | 0.28 |
