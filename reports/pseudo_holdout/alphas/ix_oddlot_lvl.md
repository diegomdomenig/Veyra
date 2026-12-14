# ix_oddlot_lvl

**Pseudo-holdout run** (one frozen run): the half-life is the in-sample one (h = 0), not chosen on this window; the in-sample tear sheet is [reports/alphas/ix_oddlot_lvl.md](../../alphas/ix_oddlot_lvl.md).

21-session mean odd-lot share of continuous volume (from 2014; flat before).

Family J, catalogue idea J16; neutralisation: industry+style; window ph (2020-01-02 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0114 |
| IC information ratio, annualised | 2.09 |
| IC t-stat (Newey-West, 10 lags) | 3.02 |
| years with positive IC | 100% |
| smoothing half-life, frozen from in-sample (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, frozen half-life | 0.03 |
| **Sharpe, net of 5 bps/side** | **-0.17** |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year | -0.29% / 0.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the frozen half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.21 | 0.04 | 0.34 | 0.02 | -0.34 | 0.57 | -0.03 | 0.62 | 0.01 | -0.50 | -0.39 | -0.25 | -0.29 | 0.31 | 0.81 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.03 | -0.65% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.14 | 1.11 | 1.10 | 1.10 | 1.08 | 1.05 | 1.05 | 1.03 | 1.05 | 1.04 | 1.03 | 0.99 | 0.97 | 0.98 | 1.00 | 0.98 | 0.99 | 0.98 | 0.98 | 0.96 |

## By year (frozen half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2020 | 1.34 | 0.60 | 0.40 |
| 2021 | 0.94 | -0.58 | -0.77 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.78 | 1.14 | 1.55 |
