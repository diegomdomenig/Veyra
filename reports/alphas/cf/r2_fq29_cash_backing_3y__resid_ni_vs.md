# r2_fq29_cash_backing_3y__resid_ni_vs

__resid_ni sized by inverse volatility.

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.22** |
| Sharpe, gross, unsmoothed | 1.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.22 / 1.20 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.22 / 1.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -31% / 9% / 14% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.49 |
| IC t-stat (Newey-West, 10 lags) | 2.15 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 2.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.82 |
| Sharpe, net, traded one session later | 0.79 |
| Sharpe, net of the cost model ($100M) | 0.53 |
| annual return, net of 5 bps | 1.17% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.34% / 0.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 0.99 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 1.19 | 0.98 |
| residual Sharpe after momentum and reversal | 1.22 | 1.22 |
| Sharpe, gross, returns clipped at ±30% | 1.22 | 1.00 |
| rank IC x 100 | 0.34 | 0.53 |
| IC t-stat | 2.15 | 2.68 |
| P&L t-stat, gross, unsmoothed | 1.77 | 1.42 |
| Sharpe, gross, best-net half-life | 1.22 | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.82 | 0.69 |
| best-net half-life | 60 | 5 |
| style R² | 0.22 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.22 | **1.22** | 0.08 | -0.02 | 0.10 |
| unsmoothed (h0) | 1.19 | 1.20 | 0.09 | -0.02 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.25 | -0.20 | -0.11 | -0.02 | 0.01 | -0.08 | 0.25 | 0.11 | -0.15 | 0.16 | 0.02 | -0.14 | 0.23 | 0.06 | -0.00 | 0.22 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.76 | 1.19 | 1.10% | 0.39% | 3.1% |
| 2 | 0.76 | 1.18 | 1.11% | 0.35% | 2.8% |
| 5 | 0.79 | 1.20 | 1.15% | 0.34% | 2.7% |
| 10 | 0.79 | 1.20 | 1.16% | 0.34% | 2.7% |
| 20 | 0.80 | 1.20 | 1.16% | 0.33% | 2.6% |
| 40 | 0.81 | 1.21 | 1.17% | 0.33% | 2.6% |
| 60 | 0.82 | 1.22 | 1.17% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.32 | 0.32 | 0.32 | 0.33 | 0.33 | 0.33 | 0.34 | 0.33 | 0.33 | 0.32 | 0.30 | 0.30 | 0.29 | 0.27 | 0.26 | 0.25 | 0.24 | 0.24 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.51 | 2.16 | 1.77 | 2.14 | 1.72 | 2.16 | 1.77 |
| 2023 | 0.17 | 0.14 | -0.28 | 0.12 | -0.34 | 0.14 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.22

- Top 1% of name-days: -31% of the gross P&L (9% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 1.71% against 1.75%).
- Against the market: long side 1.34% a year (Sharpe 0.72), short side 0.49% (Sharpe 0.31; positive = its names lagged the market); long share 73%. Raw: long 2.19%, short -0.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.51% | 0.68 | 0.31 |
| mid | 39% | 0.68% | 0.86 | 0.32 |
| high | 32% | 0.55% | 0.65 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BRBR@2019-10-17 | BRBR | 0.130% | 7.5% | 418 |
| PRAA@2004-01-02 | PRAA | 0.122% | 7.0% | 482 |
| UIS@2004-01-02 | UIS | 0.093% | 5.4% | 231 |
| HAIN@2004-01-02 | HAIN | -0.087% | -5.0% | 501 |
| IMGN@2004-01-02 | IMGN | -0.087% | -5.0% | 210 |
| FTAI@2015-05-15 | FTAI | -0.085% | -4.9% | 501 |
| SNTA@2007-02-06 | MDGL | 0.085% | 4.9% | 501 |
| SMCI@2007-03-29 | SMCI | -0.081% | -4.6% | 376 |
| AM@2014-11-05 | AM | 0.080% | 4.6% | 501 |
| EVA@2015-04-29 | EVA | 0.079% | 4.5% | 378 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00060 | 268.1% | 0.1606% | 4.6% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00212 | 67.7% | 0.1439% | 4.1% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00073 | 135.8% | -0.0997% | -2.9% |  |
| 2023-04-12 | TRTN@2016-07-13 | TRTN | -0.00290 | 32.3% | -0.0935% | -2.7% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00035 | 259.7% | 0.0913% | 2.6% |  |
| 2023-05-09 | PRAA@2004-01-02 | PRAA | -0.00294 | -30.4% | 0.0894% | 2.6% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00173 | 49.9% | 0.0861% | 2.5% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00099 | 82.8% | -0.0819% | -2.4% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00097 | 79.2% | -0.0769% | -2.2% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00066 | 109.2% | -0.0719% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.19

- Top 1% of name-days: -41% of the gross P&L (9% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 1.68% against 1.74%).
- Against the market: long side 1.36% a year (Sharpe 0.73), short side 0.46% (Sharpe 0.28; positive = its names lagged the market); long share 75%. Raw: long 2.22%, short -0.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.47% | 0.62 | 0.31 |
| mid | 39% | 0.67% | 0.89 | 0.31 |
| high | 34% | 0.59% | 0.71 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BRBR@2019-10-17 | BRBR | 0.126% | 7.2% | 418 |
| PRAA@2004-01-02 | PRAA | 0.117% | 6.7% | 482 |
| UIS@2004-01-02 | UIS | 0.095% | 5.5% | 231 |
| IMGN@2004-01-02 | IMGN | -0.086% | -5.0% | 210 |
| SNTA@2007-02-06 | MDGL | 0.086% | 4.9% | 501 |
| HAIN@2004-01-02 | HAIN | -0.080% | -4.6% | 501 |
| SMTC@2004-01-02 | SMTC | -0.078% | -4.5% | 501 |
| RMBS@2004-01-02 | RMBS | 0.078% | 4.5% | 501 |
| AM@2014-11-05 | AM | 0.077% | 4.4% | 501 |
| FTAI@2015-05-15 | FTAI | -0.077% | -4.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00062 | 268.1% | 0.1662% | 4.8% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00199 | 67.7% | 0.1348% | 3.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00072 | 135.8% | -0.0974% | -2.8% |  |
| 2023-04-12 | TRTN@2016-07-13 | TRTN | -0.00281 | 32.3% | -0.0905% | -2.6% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00034 | 259.7% | 0.0872% | 2.5% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00173 | 49.9% | 0.0862% | 2.5% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00108 | 79.2% | -0.0858% | -2.5% |  |
| 2023-05-09 | PRAA@2004-01-02 | PRAA | -0.00279 | -30.4% | 0.0847% | 2.5% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00099 | 82.8% | -0.0819% | -2.4% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00061 | 124.8% | -0.0755% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.48 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **2,738**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
