# dx_rival_deal_spillover__h32_z

Rival deal spillover: weighted count of top-10 business-text peers that became takeover targets (tender offer, merger proxy, going private) in the last 32 sessions [h=32, z].

Family D, catalogue idea L10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.36 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, best half-life | 0.04 |
| **Sharpe, net of 5 bps/side** | **-0.44** |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -1.27% |
| daily turnover | 9.0% |
| cost-model cost a year | 1.84% |
| long leg / short leg excess return a year | -0.16% / 0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | 0.03 | 0.04 | -0.02 | 0.03 | 0.06 | 0.02 | -0.00 | -0.01 | -0.03 | -0.03 | -0.04 | -0.02 | 0.09 | 0.02 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | 0.11 | -1.53% | 1.61% | 12.8% |
| 2 | -0.44 | 0.04 | -1.27% | 1.14% | 9.0% |
| 5 | -0.48 | -0.06 | -1.30% | 0.90% | 7.1% |
| 10 | -0.52 | -0.14 | -1.32% | 0.72% | 5.7% |
| 20 | -0.47 | -0.12 | -1.07% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | 0.01 | 0.02 | 0.03 | 0.11 | 0.10 | 0.09 | 0.13 | 0.21 | 0.14 | 0.24 | 0.23 | 0.18 | 0.07 | -0.03 | -0.12 | -0.09 | 0.01 | 0.17 | 0.21 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.77 | -0.21 | -0.68 |
| 2013 | 0.16 | -1.74 | -2.26 |
| 2014 | -0.14 | 1.23 | 0.72 |
| 2015 | 0.05 | 0.64 | 0.16 |
| 2016 | -0.21 | -0.26 | -0.72 |
| 2017 | 0.22 | 1.12 | 0.55 |
| 2018 | -1.01 | 0.38 | -0.10 |
| 2019 | -0.39 | -0.61 | -1.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.23 | 0.15 |
