# dx_rival_deal_spillover__h63_z

Rival deal spillover: weighted count of top-10 business-text peers that became takeover targets (tender offer, merger proxy, going private) in the last 63 sessions [h=63, z].

Family D, catalogue idea L10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.70 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, best half-life | -0.01 |
| **Sharpe, net of 5 bps/side** | **-0.34** |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year | -0.26% / 0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | 0.05 | 0.01 | -0.03 | 0.08 | 0.10 | -0.06 | 0.03 | -0.02 | -0.05 | -0.08 | -0.00 | -0.05 | 0.10 | 0.04 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.13 | -1.00% | 1.06% | 8.4% |
| 2 | -0.38 | 0.06 | -0.90% | 0.78% | 6.2% |
| 5 | -0.38 | -0.00 | -0.90% | 0.65% | 5.1% |
| 10 | -0.39 | -0.04 | -0.88% | 0.54% | 4.3% |
| 20 | -0.34 | -0.01 | -0.73% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.05 | 0.02 | -0.00 | -0.00 | 0.01 | 0.01 | 0.05 | 0.10 | 0.04 | 0.05 | 0.00 | 0.03 | -0.01 | 0.03 | 0.01 | 0.03 | 0.05 | 0.05 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.63 | 0.58 | 0.24 |
| 2013 | 0.44 | -0.46 | -0.84 |
| 2014 | -0.21 | -1.34 | -1.65 |
| 2015 | -0.39 | 1.16 | 0.86 |
| 2016 | 0.38 | -2.03 | -2.31 |
| 2017 | 0.98 | 0.85 | 0.48 |
| 2018 | -0.36 | -0.17 | -0.56 |
| 2019 | -0.66 | 1.74 | 1.41 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.02 | 0.26 |
