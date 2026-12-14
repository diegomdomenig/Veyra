# dx_patent_grant_low_attn

Unnoticed patent value: KPSS value of grants over the last w sessions / market cap x (1 - rank of Benzinga article count over the same window); 0 without grants [w=20, rank].

Family D, catalogue idea PT2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.81 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 71% |
| event IC (scored names only), mean / t-stat | -0.0028 / -1.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.28 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.09 |
| Sharpe, gross, best half-life | 1.11 |
| **Sharpe, net of 5 bps/side** | **0.74** |
| Sharpe, net, traded one session later | 0.77 |
| Sharpe, net of the cost model ($100M) | 0.67 |
| annual return, net of 5 bps | 1.14% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.42% |
| long leg / short leg excess return a year | 1.77% / -0.06% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | 0.07 | -0.06 | -0.02 | 0.16 | -0.00 | 0.08 | 0.01 | -0.11 | -0.04 | -0.11 | -0.07 | -0.21 | 0.04 | 0.08 | 0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.37 | 1.09 | 0.57% | 0.85% | 6.8% |
| 2 | 0.61 | 1.17 | 0.94% | 0.61% | 4.8% |
| 5 | 0.70 | 1.18 | 1.07% | 0.49% | 3.9% |
| 10 | 0.73 | 1.15 | 1.13% | 0.39% | 3.1% |
| 20 | 0.74 | 1.11 | 1.14% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.09 | 0.10 | 0.11 | 0.11 | 0.12 | 0.12 | 0.12 | 0.14 | 0.14 | 0.11 | 0.12 | 0.09 | 0.10 | 0.11 | 0.10 | 0.12 | 0.12 | 0.12 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.33 | -0.05 | -0.38 |
| 2013 | -0.18 | 0.52 | 0.15 |
| 2014 | 0.44 | 3.09 | 2.69 |
| 2015 | -0.11 | 1.27 | 0.88 |
| 2016 | 0.35 | 0.35 | 0.03 |
| 2017 | 0.09 | 0.55 | 0.16 |
| 2018 | 0.50 | 2.63 | 2.26 |
| 2019 | -0.21 | 0.91 | 0.50 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.44 | 0.09 | 0.46 |
