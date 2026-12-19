# r2_fq66_value_remeasured_composite

Corrected value composite: mean of the within-industry ranks of intangible-adjusted book / price (FQ46a), owner earnings / EV (FQ49a), (gross profit - stock pay) / EV (FQ50b), margin-normalised operating income / EV (FQ55c), covered net payout yield (FQ58a) and taxable income yield (FQ69), at least 3 present; ex-financials (variant a).

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.05 / 1.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.13 / 1.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -21% / 10% / -9% |
| rank IC (1 session ahead), mean | 0.0082 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 1.74 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0083 / 1.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.30 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.85 |
| Sharpe, net, traded one session later | 0.84 |
| Sharpe, net of the cost model ($100M) | 0.75 |
| annual return, net of 5 bps | 3.82% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.49% / 1.89% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.77 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 0.77 |
| residual Sharpe after momentum and reversal | 1.05 | 0.99 |
| Sharpe, gross, returns clipped at ±30% | 1.13 | 0.83 |
| rank IC x 100 | 0.82 | 1.52 |
| IC t-stat | 1.74 | 2.28 |
| P&L t-stat, gross, unsmoothed | 1.30 | 1.12 |
| Sharpe, gross, best-net half-life | 1.01 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.87 | 0.67 |
| best-net half-life | 5 | 0 |
| style R² | 0.81 | 0.92 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.05 | **1.05** | -0.03 | 0.01 | 0.00 |
| unsmoothed (h0) | 1.05 | 1.05 | -0.03 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.21 | -0.46 | -0.20 | -0.11 | -0.11 | -0.00 | 0.00 | -0.10 | 0.19 | 0.49 | 0.61 | 0.70 | 0.51 | -0.28 | 0.81 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.85 | 1.05 | 3.75% | 0.60% | 4.8% |
| 2 | 0.86 | 1.01 | 3.78% | 0.40% | 3.1% |
| 5 | 0.87 | 1.01 | 3.82% | 0.35% | 2.8% |
| 10 | 0.85 | 0.99 | 3.74% | 0.33% | 2.6% |
| 20 | 0.84 | 0.97 | 3.67% | 0.32% | 2.6% |
| 40 | 0.81 | 0.94 | 3.51% | 0.32% | 2.6% |
| 60 | 0.78 | 0.92 | 3.39% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.82 | 0.74 | 0.67 | 0.67 | 0.66 | 0.67 | 0.67 | 0.66 | 0.60 | 0.59 | 0.58 | 0.59 | 0.63 | 0.61 | 0.62 | 0.57 | 0.56 | 0.52 | 0.59 | 0.65 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.22 | 1.18 | 1.01 | 1.18 | 1.01 | 1.15 | 1.03 |
| 2023 | 0.43 | 0.90 | 0.66 | 0.90 | 0.66 | 0.84 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.05

- Top 1% of name-days: -21% of the gross P&L (10% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 4.91% against 4.60%).
- Against the market: long side 2.67% a year (Sharpe 1.11), short side 1.93% (Sharpe 0.80; positive = its names lagged the market); long share 58%. Raw: long 3.60%, short 1.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 1.44% | 0.92 | 0.32 |
| mid | 27% | 1.22% | 0.67 | 0.34 |
| high | 42% | 1.94% | 1.17 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.166% | -3.6% | 501 |
| EVA@2015-04-29 | EVA | 0.154% | 3.4% | 378 |
| DISH@2004-01-02 | DISH | -0.115% | -2.5% | 461 |
| EBS@2006-11-15 | EBS | -0.114% | -2.5% | 419 |
| RXDX@2021-03-12 |  | -0.101% | -2.2% | 178 |
| LPG@2014-05-08 | LPG | 0.099% | 2.1% | 501 |
| EGRX@2014-02-12 | EGRX | -0.093% | -2.0% | 501 |
| EBIX@2004-01-02 | EBIX | -0.090% | -2.0% | 482 |
| WOW@2017-05-25 | WOW | 0.090% | 2.0% | 357 |
| ATI@2004-01-02 | ATI | -0.087% | -1.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00117 | 268.1% | -0.3136% | -3.4% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00091 | 165.7% | -0.1515% | -1.7% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00149 | 93.9% | 0.1395% | 1.5% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00149 | -74.6% | 0.1111% | 1.2% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00086 | 124.8% | -0.1074% | -1.2% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00111 | 92.9% | -0.1031% | -1.1% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00150 | 66.5% | -0.0994% | -1.1% |  |
| 2023-08-28 | HE@2004-01-02 | HE | 0.00219 | 44.6% | 0.0976% | 1.1% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00167 | 57.7% | 0.0964% | 1.1% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00140 | -67.2% | 0.0940% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.96 | 1.05 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **5,832**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
