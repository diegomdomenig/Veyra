# dx_onvar_gated_rev

Conditioner K5: minus today's industry-relative return x (1 - rank of the overnight variance share over W sessions) [W=126, rank].

Family D, catalogue idea K5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0076 |
| IC information ratio, annualised | 1.93 |
| IC t-stat (Newey-West, 10 lags) | 4.18 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, best half-life | 0.84 |
| **Sharpe, net of 5 bps/side** | **-0.45** |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -1.20 |
| annual return, net of 5 bps | -1.39% |
| daily turnover | 29.8% |
| cost-model cost a year | 6.11% |
| long leg / short leg excess return a year | 1.42% / 1.19% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.31 | 0.05 | -0.13 | -0.06 | 0.13 | -0.48 | -0.50 | -0.19 | -0.13 | 0.16 | 0.27 | 0.15 | 0.24 | -0.11 | 0.57 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.59 | 0.73 | -14.79% | 16.17% | 128.3% |
| 2 | -2.80 | 1.25 | -7.25% | 10.24% | 81.3% |
| 5 | -1.38 | 1.33 | -3.74% | 7.07% | 56.1% |
| 10 | -0.71 | 1.19 | -2.03% | 5.18% | 41.1% |
| 20 | -0.45 | 0.84 | -1.39% | 3.76% | 29.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.76 | 0.13 | 0.09 | 0.16 | -0.11 | 0.05 | 0.17 | 0.12 | 0.03 | -0.11 | 0.04 | 0.14 | 0.10 | 0.05 | -0.21 | -0.11 | 0.13 | 0.18 | -0.12 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.43 | 2.07 | 0.63 |
| 2013 | 0.58 | 1.59 | -0.26 |
| 2014 | 1.05 | -0.55 | -1.74 |
| 2015 | 1.14 | -0.57 | -1.58 |
| 2016 | 0.72 | 2.09 | 0.85 |
| 2017 | 0.59 | 0.79 | -0.65 |
| 2018 | 0.77 | 0.11 | -1.15 |
| 2019 | 0.80 | 1.96 | 0.68 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.87 | 1.12 |
