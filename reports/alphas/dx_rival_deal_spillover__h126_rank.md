# dx_rival_deal_spillover__h126_rank

Rival deal spillover: weighted count of top-10 business-text peers that became takeover targets (tender offer, merger proxy, going private) in the last 126 sessions [h=126, rank].

Family D, catalogue idea L10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.33 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, best half-life | -0.05 |
| **Sharpe, net of 5 bps/side** | **-0.41** |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | -0.23% / 0.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | -0.01 | 0.05 | -0.03 | 0.04 | 0.03 | -0.05 | -0.02 | 0.01 | -0.02 | -0.04 | 0.05 | 0.05 | 0.06 | 0.03 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | -0.04 | -1.02% | 0.70% | 5.5% |
| 2 | -0.48 | -0.04 | -0.87% | 0.54% | 4.3% |
| 5 | -0.43 | -0.03 | -0.78% | 0.47% | 3.7% |
| 10 | -0.42 | -0.05 | -0.74% | 0.41% | 3.3% |
| 20 | -0.41 | -0.05 | -0.69% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.03 | 0.05 | 0.03 | 0.01 | 0.04 | 0.04 | 0.07 | 0.12 | 0.10 | 0.12 | 0.09 | 0.11 | 0.10 | 0.12 | 0.13 | 0.15 | 0.14 | 0.14 | 0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.22 | 0.56 | 0.18 |
| 2013 | 0.23 | -0.58 | -0.96 |
| 2014 | -0.00 | -1.21 | -1.54 |
| 2015 | 0.19 | 1.35 | 0.98 |
| 2016 | 0.08 | -1.22 | -1.52 |
| 2017 | 0.65 | -0.01 | -0.41 |
| 2018 | -0.62 | -0.85 | -1.23 |
| 2019 | -0.44 | 2.00 | 1.63 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.08 | 0.24 |
