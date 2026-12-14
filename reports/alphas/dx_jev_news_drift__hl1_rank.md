# dx_jev_news_drift__hl1_rank

Jev news flow: sum of (P(up) - P(down)) x materiality over articles known at t (direction confidence >= 0.8; earnings and price-commentary categories dropped), exponentially decayed with half-life hl sessions [hl=1, rank].

Family D, catalogue idea NW1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.28 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, best half-life | -0.12 |
| **Sharpe, net of 5 bps/side** | **-0.65** |
| Sharpe, net, traded one session later | -0.71 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year | -0.02% / -0.16% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.06 | 0.17 | -0.01 | 0.02 | -0.01 | 0.59 | -0.04 | 0.29 | 0.02 | -0.22 | -0.21 | -0.28 | -0.19 | 0.14 | 0.43 | -1.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | 0.19 | -1.50% | 1.50% | 11.9% |
| 2 | -1.03 | -0.08 | -1.37% | 1.01% | 8.0% |
| 5 | -0.93 | -0.16 | -1.25% | 0.80% | 6.3% |
| 10 | -0.80 | -0.15 | -1.12% | 0.65% | 5.2% |
| 20 | -0.65 | -0.12 | -0.96% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.17 | 0.13 | 0.17 | 0.16 | 0.13 | 0.12 | 0.14 | 0.14 | 0.13 | 0.14 | 0.17 | 0.15 | 0.14 | 0.12 | 0.07 | 0.08 | 0.08 | 0.08 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.26 | 0.12 | -0.48 |
| 2013 | 0.44 | -0.22 | -0.77 |
| 2014 | 0.07 | 0.62 | -0.05 |
| 2015 | 0.85 | 1.64 | 1.12 |
| 2016 | -0.24 | -2.16 | -2.62 |
| 2017 | 0.16 | 1.01 | 0.45 |
| 2018 | 0.01 | -0.46 | -0.97 |
| 2019 | 0.09 | -0.86 | -1.29 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.18 | 0.28 |
