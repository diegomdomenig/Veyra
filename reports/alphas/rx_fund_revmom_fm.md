# rx_fund_revmom_fm

Fundamental + macro-beta kNN (k=10): rank of 2-day peer-spread reversal plus rank of 12-1 month peer momentum.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0093 |
| IC information ratio, annualised | 2.53 |
| IC t-stat (Newey-West, 10 lags) | 6.55 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.58 |
| Sharpe, gross, best half-life | 1.26 |
| **Sharpe, net of 5 bps/side** | **0.52** |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.35 |
| annual return, net of 5 bps | 1.08% |
| daily turnover | 10.0% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year | 1.65% / 0.93% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.02 | 0.15 | -0.03 | -0.02 | 0.13 | 0.56 | -0.19 | 0.26 | -0.02 | -0.20 | -0.27 | -0.22 | -0.20 | 0.17 | 0.44 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.25 | 1.58 | -6.37% | 9.22% | 73.2% |
| 2 | -0.39 | 1.62 | -0.81% | 3.89% | 30.9% |
| 5 | 0.34 | 1.46 | 0.70% | 2.07% | 16.4% |
| 10 | 0.52 | 1.26 | 1.08% | 1.26% | 10.0% |
| 20 | 0.49 | 0.99 | 1.03% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.93 | 0.46 | 0.49 | 0.44 | 0.34 | 0.46 | 0.55 | 0.53 | 0.35 | 0.31 | 0.46 | 0.44 | 0.40 | 0.26 | 0.22 | 0.40 | 0.43 | 0.44 | 0.37 | 0.37 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.17 | 1.87 | 0.86 |
| 2013 | 0.64 | 2.28 | 1.26 |
| 2014 | 0.79 | 1.19 | 0.18 |
| 2015 | 1.49 | 1.41 | 0.80 |
| 2016 | 0.12 | 0.30 | -0.44 |
| 2017 | 0.95 | 1.51 | 0.60 |
| 2018 | 1.58 | 1.73 | 1.06 |
| 2019 | 0.73 | 0.77 | 0.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 1.03 | 1.29 |
