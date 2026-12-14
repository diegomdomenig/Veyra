# dx_onvar_gated_rev__w63_rank

Conditioner K5: minus today's industry-relative return x (1 - rank of the overnight variance share over W sessions) [W=63, rank].

Family D, catalogue idea K5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0077 |
| IC information ratio, annualised | 1.95 |
| IC t-stat (Newey-West, 10 lags) | 4.24 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, best half-life | 0.86 |
| **Sharpe, net of 5 bps/side** | **-0.43** |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -1.17 |
| annual return, net of 5 bps | -1.34% |
| daily turnover | 29.7% |
| cost-model cost a year | 6.04% |
| long leg / short leg excess return a year | 1.44% / 1.22% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.32 | 0.05 | -0.13 | -0.06 | 0.13 | -0.48 | -0.50 | -0.19 | -0.13 | 0.15 | 0.27 | 0.15 | 0.24 | -0.11 | 0.57 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.51 | 0.79 | -14.64% | 16.17% | 128.3% |
| 2 | -2.75 | 1.28 | -7.14% | 10.23% | 81.2% |
| 5 | -1.34 | 1.36 | -3.62% | 7.06% | 56.1% |
| 10 | -0.68 | 1.23 | -1.92% | 5.16% | 41.0% |
| 20 | -0.43 | 0.86 | -1.34% | 3.74% | 29.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.77 | 0.14 | 0.10 | 0.13 | -0.09 | 0.04 | 0.12 | 0.14 | 0.02 | -0.11 | 0.03 | 0.13 | 0.10 | 0.05 | -0.20 | -0.13 | 0.12 | 0.20 | -0.12 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.33 | 2.01 | 0.58 |
| 2013 | 0.54 | 1.73 | -0.11 |
| 2014 | 1.11 | -0.54 | -1.72 |
| 2015 | 1.21 | -0.61 | -1.61 |
| 2016 | 0.76 | 2.16 | 0.91 |
| 2017 | 0.62 | 0.88 | -0.55 |
| 2018 | 0.76 | 0.14 | -1.13 |
| 2019 | 0.85 | 1.91 | 0.63 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.89 | 1.18 |
