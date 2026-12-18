# r2_pr37_max_on_vs_id

Minus (intraday MAX ⟂ overnight MAX): 5 largest in 21 sessions over own std 63.

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -10% / 10% / -23% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 0.77 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 0.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.73 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.52% / 1.19% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.36.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.86 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.86 |
| residual Sharpe after momentum and reversal | 0.70 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.93 |
| rank IC x 100 | 0.18 | 0.31 |
| IC t-stat | 0.77 | 1.18 |
| P&L t-stat, gross, unsmoothed | 1.06 | 1.35 |
| Sharpe, gross, best-net half-life | 0.21 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.14 |
| best-net half-life | 60 | 2 |
| style R² | 0.33 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **0.70** | 0.07 | 0.26 | 0.23 |
| unsmoothed (h0) | 0.73 | 0.70 | 0.07 | 0.26 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.14 | -0.10 | -0.07 | 0.01 | 0.32 | -0.34 | -0.17 | -0.11 | -0.32 | 0.14 | 0.14 | 0.00 | 0.04 | -0.01 | 0.33 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | 0.73 | -1.65% | 3.06% | 24.3% |
| 2 | -0.37 | 0.50 | -0.81% | 1.66% | 13.2% |
| 5 | -0.41 | 0.31 | -0.87% | 1.28% | 10.1% |
| 10 | -0.34 | 0.25 | -0.76% | 1.06% | 8.4% |
| 20 | -0.25 | 0.24 | -0.58% | 0.89% | 7.1% |
| 40 | -0.21 | 0.19 | -0.52% | 0.75% | 6.0% |
| 60 | -0.16 | 0.21 | -0.40% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.15 | 0.03 | 0.06 | 0.07 | 0.07 | -0.06 | -0.05 | -0.04 | -0.00 | -0.06 | -0.07 | 0.01 | 0.03 | -0.03 | 0.00 | 0.00 | -0.04 | -0.05 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.07 | 0.21 | -1.06 | 0.21 | -1.06 | 0.35 | -0.01 |
| 2023 | 0.29 | 1.54 | -0.26 | 1.54 | -0.26 | 0.06 | -0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: -10% of the gross P&L (10% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.91% against 1.66%).
- Against the market: long side 0.15% a year (Sharpe 0.13), short side 1.56% (Sharpe 1.20; positive = its names lagged the market); long share 9%. Raw: long 1.04%, short 0.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.15% | -0.14 | 0.34 |
| mid | 45% | 0.75% | 0.66 | 0.34 |
| high | 64% | 1.06% | 0.93 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.132% | -7.9% | 481 |
| SNTA@2007-02-06 | MDGL | -0.129% | -7.8% | 501 |
| CUTR@2004-03-31 | CUTR | 0.108% | 6.5% | 461 |
| GME@2004-01-02 | GME | 0.106% | 6.4% | 501 |
| BBBY@2004-01-02 | BBBY | -0.092% | -5.6% | 190 |
| ICPT@2012-10-11 |  | -0.091% | -5.5% | 479 |
| AMC@2013-12-18 | AMC | 0.088% | 5.3% | 417 |
| FRC@2010-12-09 |  | -0.081% | -4.9% | 333 |
| NVAX@2004-01-02 | NVAX | -0.081% | -4.9% | 501 |
| PTIE@2004-01-02 | SAVA | -0.079% | -4.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00079 | 268.1% | -0.2121% | -6.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00085 | 198.9% | -0.1683% | -5.1% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00047 | 259.7% | 0.1216% | 3.7% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00086 | 109.2% | 0.0942% | 2.9% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00111 | 79.2% | -0.0882% | -2.7% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00100 | 87.5% | -0.0874% | -2.6% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00110 | 75.9% | -0.0834% | -2.5% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00085 | 97.0% | -0.0826% | -2.5% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00048 | 165.7% | 0.0799% | 2.4% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00063 | 124.8% | -0.0788% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.02 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **1,338**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
