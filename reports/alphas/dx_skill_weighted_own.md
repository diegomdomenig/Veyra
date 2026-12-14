# dx_skill_weighted_own

Skill-weighted ownership: holdings-weighted mean skill of a stock's active 13F holders (npos 10-500); skill = sum of the last <= 12 realised quarterly SIC2-relative returns of the filer's reported book over (n + 4), at least 4 quarters [L=12, rank].

Family D, catalogue idea O7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 3.41 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, best half-life | 0.78 |
| **Sharpe, net of 5 bps/side** | **0.52** |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.46 |
| annual return, net of 5 bps | 1.01% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.37% |
| long leg / short leg excess return a year | 0.82% / 0.67% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.09 | 0.05 | 0.04 | 0.01 | 0.08 | 0.53 | 0.01 | 0.45 | 0.04 | -0.23 | -0.31 | -0.20 | -0.27 | 0.15 | 0.45 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.42 | 0.71 | 0.84% | 0.33% | 2.6% |
| 2 | 0.46 | 0.74 | 0.92% | 0.30% | 2.4% |
| 5 | 0.48 | 0.75 | 0.95% | 0.29% | 2.3% |
| 10 | 0.49 | 0.75 | 0.96% | 0.27% | 2.1% |
| 20 | 0.52 | 0.78 | 1.01% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.46 | 0.46 | 0.46 | 0.46 | 0.47 | 0.46 | 0.48 | 0.48 | 0.48 | 0.48 | 0.47 | 0.47 | 0.47 | 0.46 | 0.46 | 0.47 | 0.45 | 0.44 | 0.43 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.36 | 0.16 | -0.16 |
| 2013 | 0.18 | -0.10 | -0.46 |
| 2014 | 0.24 | 1.51 | 1.17 |
| 2015 | 0.59 | 1.37 | 1.11 |
| 2016 | -0.03 | 0.12 | -0.13 |
| 2017 | 0.48 | 1.40 | 1.08 |
| 2018 | 1.10 | 1.68 | 1.44 |
| 2019 | 0.78 | 0.37 | 0.20 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.58 | 0.37 |
