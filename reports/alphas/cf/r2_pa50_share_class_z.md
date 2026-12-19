# r2_pa50_share_class_z

Share-class pairs (same cik, both members, 126-session return correlation >= 0.90): minus the 63-session z of the log price ratio of the two lines on the more liquid line A, plus it on B; bars to t-1.

Family PX-A, catalogue idea PA50; neutralisation: market; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.30** |
| Sharpe, gross, unsmoothed | -0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.31 / -0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.30 / -0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 184% / 10% / 132% |
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0220 / 1.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.80 |
| Sharpe, net, traded one session later | -0.74 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -6.59% |
| daily turnover | 3.9% |
| cost-model cost a year | 2.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -2.40% / -3.86% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 1% |

## Two neutralisations

Headline: **market** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market+style. Correlation of their daily gross P&L: 0.67.

| metric | **market** (headline) | market+style |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.30 | 0.33 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | -0.30 | 0.04 |
| residual Sharpe after momentum and reversal | -0.31 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | -0.30 | 0.33 |
| rank IC x 100 | n/a | n/a |
| IC t-stat | n/a | n/a |
| P&L t-stat, gross, unsmoothed | -0.40 | 0.05 |
| Sharpe, gross, best-net half-life | -0.60 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 | 0.21 |
| best-net half-life | 60 | 20 |
| style R² | 0.04 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.30 | **-0.31** | -0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | -0.30 | -0.31 | -0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.07 | -0.07 | 0.07 | -0.03 | 0.03 | -0.09 | 0.00 | -0.02 | -0.02 | 0.01 | -0.08 | 0.06 | -0.03 | -0.00 | 0.04 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | -0.30 | -8.36% | 4.99% | 39.6% |
| 2 | -0.77 | -0.57 | -7.85% | 1.86% | 14.8% |
| 5 | -0.82 | -0.67 | -8.16% | 1.19% | 9.4% |
| 10 | -0.95 | -0.84 | -9.38% | 0.87% | 6.9% |
| 20 | -0.85 | -0.75 | -8.46% | 0.68% | 5.4% |
| 40 | -0.79 | -0.71 | -7.77% | 0.54% | 4.3% |
| 60 | -0.68 | -0.60 | -6.59% | 0.50% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | nan | -0.45 | -0.91 | -0.45 | -0.91 | -0.77 | -0.84 |
| 2023 | nan | -0.11 | -0.68 | -0.11 | -0.68 | -0.39 | -0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.30

- Top 1% of name-days: 184% of the gross P&L (10% of the absolute contributions); top 10 names: 132%.
- Returns clipped at ±30%: gross Sharpe -0.30 (return a year -3.12% against -3.12%).
- Against the market: long side 0.18% a year (Sharpe 0.02), short side -3.31% (Sharpe -0.41; positive = its names lagged the market); long share -6%. Raw: long 1.11%, short -4.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | -0.29% | -0.05 | 0.10 |
| mid | -261% | 8.17% | 1.21 | 0.41 |
| high | 352% | -10.99% | -1.22 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| Z@2011-07-20 | Z | -8.233% | 263.7% | 501 |
| LBTYK@2005-09-07 | LBTYK | 4.561% | -146.1% | 501 |
| NWSA@2013-07-01 | NWSA | 3.383% | -108.3% | 501 |
| LGF@2004-01-02 | LGF.A | 2.109% | -67.5% | 187 |
| BRK.B@2004-01-02 | BRK.B | -1.186% | 38.0% | 189 |
| BRK.A@2004-01-02 | BRK.A | -1.181% | 37.8% | 312 |
| LGF.B@2016-12-09 | LGF.B | -1.132% | 36.2% | 314 |
| NYLD@2013-07-17 | CWEN | -0.856% | 27.4% | 501 |
| LBRDK@2014-11-05 | LBRDK | -0.801% | 25.6% | 501 |
| FWONK@2017-01-25 | FWONK | -0.782% | 25.0% | 471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-11-14 | Z@2011-07-20 | Z | -0.24288 | 12.2% | -2.9722% | 47.9% |  |
| 2022-05-06 | NWSA@2013-07-01 | NWSA | -0.18350 | -13.3% | 2.4368% | -39.3% |  |
| 2022-10-04 | LGF.B@2016-12-09 | LGF.B | 0.16488 | 13.4% | 2.2044% | -35.5% |  |
| 2022-03-07 | UAA@2016-12-07 | UAA | 0.22602 | -9.4% | -2.1180% | 34.1% |  |
| 2023-05-26 | LGF@2004-01-02 | LGF.A | 0.13438 | 13.8% | 1.8499% | -29.8% |  |
| 2023-11-28 | NYLD@2013-07-17 | CWEN | -0.17329 | 10.3% | -1.7807% | 28.7% |  |
| 2022-03-09 | UAA@2016-12-07 | UAA | 0.22390 | 7.5% | 1.6884% | -27.2% |  |
| 2022-11-11 | LGF.B@2016-12-09 | LGF.B | 0.17152 | 9.6% | 1.6539% | -26.6% |  |
| 2023-12-13 | Z@2011-07-20 | Z | -0.16372 | 10.0% | -1.6421% | 26.4% |  |
| 2022-07-28 | LBRDK@2014-11-05 | LBRDK | 0.16753 | -9.7% | -1.6298% | 26.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **6,420**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
