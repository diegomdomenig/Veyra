# dx_vwap_twap_accum__w20_rank

Mean of (VWAP - TWAP) / (high - low) to 15:30 over W sessions (volume concentrated at high prices = accumulation) [W=20, rank].

Family D, catalogue idea M11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -1.39 |
| IC t-stat (Newey-West, 10 lags) | -3.88 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, best half-life | -0.51 |
| **Sharpe, net of 5 bps/side** | **-1.23** |
| Sharpe, net, traded one session later | -1.24 |
| Sharpe, net of the cost model ($100M) | -1.35 |
| annual return, net of 5 bps | -1.67% |
| daily turnover | 5.8% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year | -0.54% / -0.18% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.06 | 0.08 | -0.03 | -0.06 | 0.04 | -0.21 | -0.03 | -0.16 | -0.10 | 0.04 | 0.07 | -0.09 | 0.08 | -0.02 | 0.10 | -1.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.16 | -0.29 | -3.95% | 3.33% | 26.5% |
| 2 | -1.71 | -0.25 | -2.16% | 1.60% | 12.7% |
| 5 | -1.46 | -0.35 | -1.88% | 1.18% | 9.3% |
| 10 | -1.36 | -0.46 | -1.79% | 0.93% | 7.4% |
| 20 | -1.23 | -0.51 | -1.67% | 0.73% | 5.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.25 | -0.25 | -0.25 | -0.23 | -0.22 | -0.21 | -0.22 | -0.22 | -0.24 | -0.25 | -0.23 | -0.25 | -0.24 | -0.26 | -0.27 | -0.26 | -0.30 | -0.32 | -0.30 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.42 | -0.08 | -0.86 |
| 2013 | -0.07 | 0.99 | 0.16 |
| 2014 | -0.46 | -0.27 | -1.12 |
| 2015 | -0.01 | 0.18 | -0.56 |
| 2016 | -0.28 | -1.12 | -1.75 |
| 2017 | -0.41 | -1.76 | -2.52 |
| 2018 | -0.66 | -1.33 | -1.96 |
| 2019 | -0.17 | -0.29 | -0.96 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | -0.34 | -0.26 |
