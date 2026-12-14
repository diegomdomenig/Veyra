# dx_llm_buyback_plan

Stated buyback plans (MD&A, LLM read -2..2): long new or larger programmes, short suspensions, held h sessions or until the next filing states a plan [h=126, rank].

Family D, catalogue idea CA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0054 |
| IC information ratio, annualised | -1.40 |
| IC t-stat (Newey-West, 10 lags) | -4.07 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 85% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.47 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.29** |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | 0.89% / -0.79% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.01 | -0.14 | 0.08 | -0.02 | -0.07 | -0.02 | 0.03 | 0.03 | 0.01 | 0.02 | 0.01 | 0.18 | 0.03 | -0.02 | 0.07 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.16 | -0.54% | 0.53% | 4.2% |
| 2 | -0.33 | 0.11 | -0.50% | 0.42% | 3.3% |
| 5 | -0.32 | 0.09 | -0.50% | 0.39% | 3.1% |
| 10 | -0.31 | 0.08 | -0.48% | 0.36% | 2.9% |
| 20 | -0.29 | 0.08 | -0.45% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.54 | -0.58 | -0.56 | -0.58 | -0.58 | -0.54 | -0.54 | -0.57 | -0.58 | -0.57 | -0.60 | -0.59 | -0.60 | -0.60 | -0.57 | -0.56 | -0.60 | -0.58 | -0.58 | -0.62 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.36 | 0.57 | 0.22 |
| 2013 | -0.81 | -1.12 | -1.57 |
| 2014 | -0.76 | 0.16 | -0.31 |
| 2015 | -1.45 | 0.28 | -0.08 |
| 2016 | 0.13 | -0.31 | -0.66 |
| 2017 | -0.47 | 1.13 | 0.74 |
| 2018 | -0.59 | -1.02 | -1.41 |
| 2019 | 0.01 | 0.54 | 0.17 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.68 | -0.55 | -0.38 |
