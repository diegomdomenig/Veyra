# dx_rumor_fade__h5_rank

Fade takeover rumours: -1 after a session with a Benzinga 'rumors' article, a market-model residual above +3% and no merger/tender filing or item-1.01/2.01 8-K known that session; linear decay over h sessions [h=5, rank].

Family D, catalogue idea NW6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0045 |
| IC information ratio, annualised | -0.68 |
| IC t-stat (Newey-West, 10 lags) | -1.99 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, best half-life | 1.31 |
| **Sharpe, net of 5 bps/side** | **0.94** |
| Sharpe, net, traded one session later | 0.90 |
| Sharpe, net of the cost model ($100M) | 0.61 |
| annual return, net of 5 bps | 3.74% |
| daily turnover | 9.7% |
| cost-model cost a year | 2.54% |
| long leg / short leg excess return a year | -0.07% / 5.18% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.17 | 0.01 | -0.04 | 0.00 | -0.14 | -0.00 | -0.03 | -0.03 | -0.07 | 0.03 | -0.01 | 0.13 | -0.06 | -0.01 | 0.09 | 1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.86 | 1.00% | 5.91% | 46.9% |
| 2 | 0.56 | 1.10 | 3.41% | 3.08% | 24.4% |
| 5 | 0.82 | 1.28 | 3.91% | 1.89% | 15.0% |
| 10 | 0.94 | 1.31 | 3.74% | 1.22% | 9.7% |
| 20 | 0.90 | 1.19 | 3.13% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.45 | -0.43 | -0.37 | -0.53 | -0.39 | -0.26 | -0.26 | -0.24 | -0.22 | -0.15 | -0.03 | -0.22 | -0.20 | -0.25 | -0.21 | -0.45 | -0.39 | -0.51 | -0.37 | -0.37 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.22 | 3.40 | 3.01 |
| 2013 | -0.87 | 2.29 | 1.92 |
| 2014 | -0.73 | 2.11 | 1.76 |
| 2015 | -0.60 | -0.12 | -0.53 |
| 2016 | 0.67 | 2.63 | 2.28 |
| 2017 | -0.47 | 0.19 | -0.20 |
| 2018 | 0.12 | 0.04 | -0.31 |
| 2019 | -0.56 | -0.09 | -0.45 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.53 | -0.49 | -0.26 |
