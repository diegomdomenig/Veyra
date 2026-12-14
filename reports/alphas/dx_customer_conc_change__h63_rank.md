# dx_customer_conc_change__h63_rank

Major-customer change: change in the largest 10%-customer share (10-K text) against the previous fiscal year, held h sessions after the 10-K [h=63, rank].

Family D, catalogue idea SG3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.26 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, best half-life | 0.49 |
| **Sharpe, net of 5 bps/side** | **0.31** |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 1.12% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year | -1.18% / 2.85% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 2% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.00 | -0.03 | 0.02 | 0.01 | 0.04 | -0.05 | 0.01 | -0.02 | 0.02 | 0.01 | 0.01 | 0.03 | 0.01 | -0.05 | 0.01 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.34 | 0.15% | 1.20% | 9.6% |
| 2 | 0.25 | 0.44 | 0.91% | 0.40% | 3.2% |
| 5 | 0.31 | 0.49 | 1.12% | 0.37% | 3.0% |
| 10 | 0.28 | 0.45 | 1.01% | 0.36% | 2.8% |
| 20 | 0.15 | 0.32 | 0.55% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.11 | 0.29 | 0.25 | 0.15 | 0.43 | 0.38 | 0.65 | 0.83 | 0.71 | 0.95 | 1.01 | 0.94 | 0.79 | 0.82 | 0.81 | 0.76 | 0.75 | 0.62 | 0.71 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.47 | 0.05 | -0.12 |
| 2013 | -0.91 | -1.74 | -1.93 |
| 2014 | -0.90 | 0.99 | 0.80 |
| 2015 | 1.71 | 1.92 | 1.75 |
| 2016 | 0.56 | 0.79 | 0.64 |
| 2017 | 1.45 | -0.57 | -0.78 |
| 2018 | 1.43 | 1.53 | 1.35 |
| 2019 | -5.55 | 0.56 | 0.41 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
