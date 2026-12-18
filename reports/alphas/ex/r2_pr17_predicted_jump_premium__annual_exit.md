# r2_pr17_predicted_jump_premium__annual_exit

As __annual, 0 once the event looks done (recent event or a gap at t).

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.73 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.89 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 129% / 19% / 3% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.81 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.42 |
| Sharpe, net, traded one session later | -0.71 |
| Sharpe, net of the cost model ($100M) | -1.42 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / -0.27% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.77 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.87 | 0.77 |
| residual Sharpe after momentum and reversal | 0.73 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.79 |
| rank IC x 100 | 0.10 | 0.11 |
| IC t-stat | 0.81 | 0.94 |
| P&L t-stat, gross, unsmoothed | 2.65 | 2.22 |
| Sharpe, gross, best-net half-life | 0.02 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.66 | -0.55 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.73** | 0.01 | 0.08 | 0.03 |
| unsmoothed (h0) | 0.87 | 0.73 | 0.01 | 0.08 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.06 | -0.04 | -0.01 | -0.00 | 0.09 | -0.13 | -0.04 | -0.27 | 0.03 | 0.04 | 0.09 | 0.13 | 0.12 | -0.10 | 0.11 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.42 | 0.87 | -2.38% | 3.59% | 28.5% |
| 2 | -1.00 | 0.54 | -1.66% | 2.32% | 18.4% |
| 5 | -1.15 | 0.20 | -1.73% | 1.78% | 14.1% |
| 10 | -1.28 | -0.08 | -1.74% | 1.38% | 11.0% |
| 20 | -1.21 | -0.20 | -1.57% | 1.07% | 8.5% |
| 40 | -0.87 | -0.07 | -1.16% | 0.81% | 6.4% |
| 60 | -0.66 | 0.02 | -0.91% | 0.69% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.03 | -0.06 | -0.08 | -0.15 | -0.15 | -0.21 | -0.29 | -0.30 | -0.18 | -0.15 | -0.13 | -0.11 | -0.20 | -0.13 | -0.01 | -0.13 | -0.10 | -0.14 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.83 | -0.94 | 1.83 | -0.94 | -0.52 | -1.34 |
| 2013 | 0.29 | 0.54 | -2.84 | 0.54 | -2.84 | 1.34 | 0.49 |
| 2014 | 0.50 | 1.35 | -1.82 | 1.35 | -1.82 | -0.31 | -1.26 |
| 2015 | 0.48 | 0.16 | -2.36 | 0.16 | -2.36 | -0.01 | -0.64 |
| 2016 | 0.08 | 2.14 | -0.68 | 2.14 | -0.68 | 2.06 | 1.46 |
| 2017 | -0.03 | 1.74 | -0.78 | 1.74 | -0.78 | -1.18 | -1.97 |
| 2018 | -0.48 | -0.71 | -3.50 | -0.71 | -3.50 | -1.50 | -2.25 |
| 2019 | -0.36 | -0.58 | -3.10 | -0.58 | -3.10 | -1.22 | -1.91 |
| 2020 | 0.46 | 1.86 | 0.47 | 1.86 | 0.47 | -0.74 | -1.24 |
| 2021 | -0.07 | 0.10 | -1.99 | 0.10 | -1.99 | 1.99 | 1.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: 129% of the gross P&L (19% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.37% against 1.45%).
- Against the market: long side 1.46% a year (Sharpe 0.80), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 100%. Raw: long 9.31%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.60% | 0.49 | 0.32 |
| mid | 28% | 0.40% | 0.41 | 0.33 |
| high | 31% | 0.45% | 0.51 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PVAC@2016-12-28 | PVAC | 0.110% | 7.6% | 257 |
| GES@2004-01-02 | GES | -0.096% | -6.6% | 2517 |
| GIII@2004-01-02 | GIII | 0.087% | 6.0% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.074% | -5.1% | 2517 |
| PLT@2004-01-02 | POLY | 0.072% | 5.0% | 2517 |
| MOV@2004-01-02 | MOV | 0.069% | 4.7% | 2517 |
| BWS@2004-01-02 | CAL | -0.061% | -4.2% | 2517 |
| CREE@2004-01-02 | WOLF | -0.056% | -3.8% | 2517 |
| BBBY@2004-01-02 | BBBY | -0.054% | -3.7% | 2496 |
| OMER@2009-10-08 | OMER | 0.050% | 3.5% | 1559 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-17 | BWS@2004-01-02 | CAL | 0.03045 | -32.5% | -0.9885% | -6.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00616 | 146.0% | 0.8993% | 6.2% |  |
| 2020-03-17 | NUS@2004-01-02 | NUS | 0.03459 | -20.3% | -0.7019% | -4.8% |  |
| 2020-03-17 | ATU@2004-01-02 | EPAC | 0.03611 | 19.0% | 0.6858% | 4.7% |  |
| 2020-03-13 | BXC@2004-12-14 | BXC | 0.02115 | 22.9% | 0.4849% | 3.3% |  |
| 2020-03-17 | AGX@2007-08-22 | AGX | 0.03034 | 14.2% | 0.4306% | 3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00243 | 171.6% | 0.4161% | 2.9% |  |
| 2020-03-17 | FIVE@2012-07-19 | FIVE | 0.03371 | 12.3% | 0.4157% | 2.9% |  |
| 2015-08-25 | DAKT@2004-01-02 | DAKT | 0.02027 | -20.3% | -0.4110% | -2.8% |  |
| 2020-03-17 | PLT@2004-01-02 | PLT | 0.03472 | 10.6% | 0.3684% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | -0.07 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **6,386**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
