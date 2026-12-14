# dx_secondary_supply_recovery__h10_rank

Long for 10 sessions after a share offering becomes public (EDGAR offering / resale prospectus, no note programmes), sized by the day-0 fall against the industry [h=10, rank].

Family D, catalogue idea F10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.59 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, best half-life | -0.30 |
| **Sharpe, net of 5 bps/side** | **-0.89** |
| Sharpe, net, traded one session later | -0.88 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | -1.45% |
| daily turnover | 5.6% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year | -0.19% / -0.31% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.08 | 0.02 | -0.06 | 0.01 | 0.04 | 0.03 | -0.09 | -0.02 | 0.03 | 0.05 | 0.05 | -0.08 | 0.09 | 0.00 | 0.04 | -1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.58 | -0.19 | -4.48% | 3.68% | 29.2% |
| 2 | -1.08 | -0.05 | -2.63% | 2.26% | 17.9% |
| 5 | -1.04 | -0.19 | -2.17% | 1.54% | 12.2% |
| 10 | -1.02 | -0.30 | -1.84% | 1.06% | 8.4% |
| 20 | -0.89 | -0.30 | -1.45% | 0.71% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.05 | -0.12 | -0.17 | -0.22 | -0.28 | -0.19 | -0.24 | -0.38 | -0.27 | -0.23 | -0.23 | -0.14 | -0.05 | 0.02 | 0.02 | 0.03 | -0.09 | -0.12 | -0.20 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.29 | 1.92 | 1.23 |
| 2013 | -0.22 | -1.69 | -2.43 |
| 2014 | -0.33 | -1.19 | -1.80 |
| 2015 | -1.17 | -0.70 | -1.26 |
| 2016 | 1.34 | -0.11 | -0.57 |
| 2017 | -0.19 | -0.41 | -1.06 |
| 2018 | -0.16 | -0.81 | -1.33 |
| 2019 | -0.53 | 0.64 | -0.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.06 | 0.02 |
