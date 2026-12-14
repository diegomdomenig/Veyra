# dx_insider_opportunistic

Opportunistic insiders' net open-market purchases (P - S value; owners who traded in each of the 3 previous years but never in one common month) over the last w sessions, over market cap [w=21, rank].

Family D, catalogue idea IN2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 2.27 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | -0.0033 / -1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.96 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, best half-life | -0.13 |
| **Sharpe, net of 5 bps/side** | **-0.59** |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year | 0.40% / -0.59% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.12 | -0.14 | 0.01 | -0.00 | -0.04 | -0.55 | -0.06 | -0.35 | -0.01 | 0.22 | 0.33 | 0.20 | 0.36 | -0.17 | 0.45 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | 0.35 | -1.11% | 1.39% | 11.0% |
| 2 | -0.63 | 0.18 | -0.97% | 0.99% | 7.9% |
| 5 | -0.65 | 0.04 | -1.01% | 0.82% | 6.5% |
| 10 | -0.64 | -0.06 | -1.01% | 0.66% | 5.2% |
| 20 | -0.59 | -0.13 | -0.96% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.25 | 0.22 | 0.26 | 0.31 | 0.29 | 0.24 | 0.21 | 0.20 | 0.22 | 0.22 | 0.21 | 0.21 | 0.27 | 0.27 | 0.29 | 0.28 | 0.28 | 0.30 | 0.33 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.42 | 0.59 | 0.14 |
| 2013 | 0.54 | -0.86 | -1.43 |
| 2014 | 0.32 | -1.16 | -1.74 |
| 2015 | 0.82 | -1.68 | -2.09 |
| 2016 | -0.51 | 1.88 | 1.43 |
| 2017 | 0.12 | -1.10 | -1.56 |
| 2018 | -0.12 | -0.38 | -0.82 |
| 2019 | 0.48 | 1.13 | 0.74 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.32 | 0.13 |
