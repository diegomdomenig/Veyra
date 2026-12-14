# dx_div_change_drift__h60_rank

Dividend changes at the ex-date: +1 for initiations (first payment in 504 sessions) and raises over 15%, -1 for cuts over 10% and for an omitted quarterly payment (1.5x the last gap + 10 sessions), held h sessions (a later ordinary payment ends it) [h=60, rank].

Family D, catalogue idea CA11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -1.29 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, best half-life | 0.44 |
| **Sharpe, net of 5 bps/side** | **0.04** |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year | 0.29% / 0.51% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | -0.03 | -0.01 | 0.06 | -0.04 | 0.12 | 0.00 | 0.17 | 0.02 | -0.05 | -0.09 | 0.08 | -0.05 | 0.05 | 0.07 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.35 | -0.50% | 0.92% | 7.3% |
| 2 | -0.10 | 0.37 | -0.19% | 0.66% | 5.2% |
| 5 | -0.01 | 0.42 | -0.01% | 0.56% | 4.5% |
| 10 | 0.04 | 0.44 | 0.07% | 0.50% | 3.9% |
| 20 | 0.04 | 0.43 | 0.06% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.26 | -0.27 | -0.28 | -0.26 | -0.28 | -0.29 | -0.32 | -0.31 | -0.27 | -0.33 | -0.34 | -0.31 | -0.39 | -0.41 | -0.41 | -0.37 | -0.39 | -0.42 | -0.40 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.31 | 0.93 | 0.50 |
| 2013 | -0.58 | 1.31 | 0.86 |
| 2014 | -0.37 | 0.54 | 0.05 |
| 2015 | -0.33 | 1.48 | 1.11 |
| 2016 | 0.41 | 0.67 | 0.32 |
| 2017 | -0.58 | 1.28 | 0.89 |
| 2018 | 0.27 | -1.05 | -1.51 |
| 2019 | -0.31 | -1.53 | -1.89 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.32 | -0.22 |
