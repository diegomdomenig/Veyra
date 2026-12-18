# r2_fs77_cfo_reclass_up__w504

As the main score, events of the last 504 sessions (periods first reported within 670 days of the recast, for the look-back cap).

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.43 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.41 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 234% / 37% / 98% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 1.08 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0020 / -0.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.65% / -0.63% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.53 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.30 | 0.42 |
| residual Sharpe after momentum and reversal | 0.43 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.51 |
| rank IC x 100 | 0.15 | 0.29 |
| IC t-stat | 1.08 | 2.36 |
| P&L t-stat, gross, unsmoothed | 1.01 | 1.31 |
| Sharpe, gross, best-net half-life | 0.43 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.33 |
| best-net half-life | 20 | 10 |
| style R² | 0.03 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.43 | **0.43** | -0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.30 | 0.29 | -0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.04 | -0.00 | -0.07 | 0.06 | 0.04 | 0.01 | 0.01 | -0.06 | -0.00 | 0.05 | 0.04 | 0.06 | -0.03 | -0.09 | 0.03 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.30 | 0.09% | 0.37% | 3.0% |
| 2 | 0.11 | 0.36 | 0.27% | 0.33% | 2.6% |
| 5 | 0.15 | 0.40 | 0.36% | 0.32% | 2.5% |
| 10 | 0.19 | 0.43 | 0.45% | 0.31% | 2.4% |
| 20 | 0.20 | 0.43 | 0.46% | 0.30% | 2.4% |
| 40 | 0.17 | 0.40 | 0.38% | 0.29% | 2.3% |
| 60 | 0.12 | 0.36 | 0.28% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.15 | 0.14 | 0.14 | 0.15 | 0.14 | 0.14 | 0.14 | 0.14 | 0.13 | 0.12 | 0.12 | 0.10 | 0.10 | 0.09 | 0.10 | 0.08 | 0.09 | 0.13 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.67 | -1.58 | -1.85 | -1.53 | -1.84 | -1.58 | -1.85 |
| 2013 | 0.10 | 2.37 | 2.09 | 2.27 | 1.95 | 2.37 | 2.09 |
| 2014 | -0.12 | 0.54 | 0.24 | 0.49 | 0.14 | 0.54 | 0.24 |
| 2015 | 0.22 | 1.40 | 1.11 | 1.32 | 1.00 | 1.40 | 1.11 |
| 2016 | -0.17 | 1.03 | 0.75 | 1.02 | 0.71 | 1.03 | 0.75 |
| 2017 | 1.22 | 0.24 | -0.06 | 0.20 | -0.13 | 0.24 | -0.06 |
| 2018 | 0.37 | -0.50 | -0.78 | -0.55 | -0.85 | -0.50 | -0.78 |
| 2019 | 0.61 | -0.00 | -0.23 | -0.54 | -0.81 | -0.00 | -0.23 |
| 2020 | 0.18 | 0.01 | -0.16 | -0.23 | -0.42 | 0.01 | -0.16 |
| 2021 | -0.23 | 1.41 | 1.20 | 1.34 | 1.11 | 1.41 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.43

- Top 1% of name-days: 234% of the gross P&L (37% of the absolute contributions); top 10 names: 98%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.93% against 1.01%).
- Against the market: long side 1.65% a year (Sharpe 0.85), short side -0.63% (Sharpe -0.32; positive = its names lagged the market); long share 161%. Raw: long 9.52%, short -8.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 0.87% | 0.56 | 0.31 |
| mid | 45% | 0.45% | 0.30 | 0.32 |
| high | -31% | -0.31% | -0.21 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DVN@2004-01-02 | DVN | 0.303% | 30.1% | 2517 |
| CWH@2016-10-07 | CWH | 0.276% | 27.4% | 1070 |
| AMD@2004-01-02 | AMD | 0.273% | 27.1% | 1532 |
| RUN@2015-08-05 | RUN | -0.251% | -24.9% | 1300 |
| MARA@2014-07-28 | MARA | 0.228% | 22.7% | 251 |
| PZZA@2004-01-02 | PZZA | -0.212% | -21.0% | 2517 |
| UNT@2004-01-02 | UNT | 0.198% | 19.7% | 1929 |
| CREE@2004-01-02 | WOLF | -0.183% | -18.2% | 2517 |
| MUR@2004-01-02 | MUR | 0.182% | 18.1% | 2517 |
| CELH@2017-05-24 | CELH | 0.169% | 16.8% | 293 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02023 | 38.8% | -0.7843% | -7.8% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02079 | -31.0% | 0.6453% | 6.4% |  |
| 2020-03-18 | CWH@2016-10-07 | CWH | 0.01868 | -33.2% | -0.6194% | -6.2% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01226 | 46.3% | -0.5684% | -5.7% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.01623 | -33.7% | 0.5469% | 5.4% |  |
| 2020-03-18 | ARC@2004-02-12 | HTH | 0.02058 | -26.5% | -0.5458% | -5.4% |  |
| 2020-03-24 | CWH@2016-10-07 | CWH | 0.01878 | 29.0% | 0.5454% | 5.4% |  |
| 2020-03-19 | PETQ@2017-07-21 | PETQ | -0.01920 | 28.0% | -0.5382% | -5.4% |  |
| 2020-03-19 | ASF@2004-01-02 | NSP | -0.02090 | 25.1% | -0.5242% | -5.2% |  |
| 2020-03-19 | UHS@2004-01-02 | UHS | -0.01942 | 25.3% | -0.4921% | -4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: 240% of the gross P&L (37% of the absolute contributions); top 10 names: 118%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.65% against 0.71%).
- Against the market: long side 1.22% a year (Sharpe 0.60), short side -0.50% (Sharpe -0.24; positive = its names lagged the market); long share 169%. Raw: long 9.09%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 144% | 1.02% | 0.66 | 0.31 |
| mid | 42% | 0.30% | 0.20 | 0.32 |
| high | -86% | -0.61% | -0.40 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | -0.285% | -40.1% | 1300 |
| CWH@2016-10-07 | CWH | 0.267% | 37.5% | 1070 |
| MARA@2014-07-28 | MARA | 0.262% | 36.9% | 251 |
| AMD@2004-01-02 | AMD | 0.260% | 36.6% | 1532 |
| UNT@2004-01-02 | UNT | 0.235% | 33.1% | 1929 |
| PZZA@2004-01-02 | PZZA | -0.211% | -29.7% | 2517 |
| CREE@2004-01-02 | WOLF | -0.184% | -25.9% | 2517 |
| PETD@2004-01-02 | PDCE | 0.184% | 25.9% | 2475 |
| CELH@2017-05-24 | CELH | 0.159% | 22.4% | 293 |
| BCEI@2011-12-15 |  | 0.155% | 21.7% | 1519 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MUR@2004-01-02 | MUR | 0.01778 | -42.5% | -0.7556% | -10.6% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.01749 | 38.8% | -0.6778% | -9.5% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | 0.01742 | -37.4% | -0.6516% | -9.2% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.01729 | -33.7% | 0.5828% | 8.2% |  |
| 2020-03-18 | CRMT@2004-01-02 | CRMT | 0.01585 | -35.2% | -0.5587% | -7.9% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01201 | 46.3% | -0.5566% | -7.8% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.01765 | -31.0% | 0.5477% | 7.7% |  |
| 2020-03-18 | CWH@2016-10-07 | CWH | 0.01558 | -33.2% | -0.5168% | -7.3% |  |
| 2020-03-19 | PETQ@2017-07-21 | PETQ | -0.01729 | 28.0% | -0.4847% | -6.8% |  |
| 2020-03-18 | ARC@2004-02-12 | HTH | 0.01756 | -26.5% | -0.4656% | -6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.05 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **32,524**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
