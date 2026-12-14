# dx_rival_deal_spillover__h126_z

Rival deal spillover: weighted count of top-10 business-text peers that became takeover targets (tender offer, merger proxy, going private) in the last 126 sessions [h=126, z].

Family D, catalogue idea L10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.93 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, best half-life | 0.13 |
| **Sharpe, net of 5 bps/side** | **-0.22** |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 3.8% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year | -0.17% / 0.45% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | 0.01 | 0.04 | -0.03 | 0.05 | 0.05 | -0.04 | -0.02 | -0.00 | -0.05 | -0.04 | 0.02 | 0.03 | 0.08 | 0.03 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.12 | -0.72% | 0.72% | 5.7% |
| 2 | -0.24 | 0.15 | -0.50% | 0.56% | 4.4% |
| 5 | -0.22 | 0.13 | -0.45% | 0.48% | 3.8% |
| 10 | -0.24 | 0.10 | -0.48% | 0.42% | 3.3% |
| 20 | -0.27 | 0.05 | -0.51% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.10 | 0.13 | 0.10 | 0.10 | 0.12 | 0.12 | 0.16 | 0.20 | 0.17 | 0.19 | 0.17 | 0.19 | 0.16 | 0.18 | 0.19 | 0.20 | 0.21 | 0.20 | 0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.34 | 0.70 | 0.33 |
| 2013 | 0.21 | -0.69 | -1.08 |
| 2014 | 0.01 | -1.13 | -1.47 |
| 2015 | 0.28 | 1.39 | 1.05 |
| 2016 | 0.14 | -1.15 | -1.45 |
| 2017 | 0.82 | 0.48 | 0.06 |
| 2018 | -0.47 | -0.73 | -1.15 |
| 2019 | -0.43 | 2.15 | 1.83 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.01 | 0.34 |
