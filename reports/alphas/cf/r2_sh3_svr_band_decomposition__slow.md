# r2_sh3_svr_band_decomposition__slow

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; the slow band -(E42 - E168).

Family SH, catalogue idea SH3; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.54** |
| Sharpe, gross, unsmoothed | 1.34 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 1.52 / 1.34 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.61 / 1.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 10% / 32% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 0.85 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.03 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.16 |
| Sharpe, net, traded one session later | 1.12 |
| Sharpe, net of the cost model ($100M) | 0.80 |
| annual return, net of 5 bps | 1.82% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / 1.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.54 | 1.09 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 1.34 | 0.94 |
| residual Sharpe after momentum and reversal | 1.52 | 1.02 |
| Sharpe, gross, returns clipped at ±30% | 1.61 | 1.16 |
| rank IC x 100 | 0.13 | 0.07 |
| IC t-stat | 0.85 | 0.41 |
| P&L t-stat, gross, unsmoothed | 2.03 | 1.47 |
| Sharpe, gross, best-net half-life | 1.54 | 1.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.16 | 0.75 |
| best-net half-life | 40 | 40 |
| style R² | 0.31 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.54 | **1.52** | 0.05 | -0.00 | 0.02 |
| unsmoothed (h0) | 1.34 | 1.34 | 0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.21 | -0.09 | 0.21 | 0.05 | 0.06 | 0.04 | 0.12 | -0.07 | -0.31 | 0.09 | -0.18 | -0.04 | -0.25 | -0.07 | 0.05 | 0.31 | 1.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.72 | 1.34 | 1.11% | 0.71% | 5.6% |
| 2 | 0.92 | 1.42 | 1.42% | 0.51% | 4.0% |
| 5 | 1.03 | 1.49 | 1.56% | 0.44% | 3.5% |
| 10 | 1.08 | 1.52 | 1.64% | 0.40% | 3.2% |
| 20 | 1.12 | 1.52 | 1.70% | 0.37% | 2.9% |
| 40 | 1.16 | 1.54 | 1.82% | 0.34% | 2.7% |
| 60 | 1.12 | 1.48 | 1.80% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.14 | 0.15 | 0.16 | 0.15 | 0.15 | 0.14 | 0.14 | 0.15 | 0.14 | 0.14 | 0.13 | 0.12 | 0.12 | 0.13 | 0.10 | 0.10 | 0.10 | 0.10 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.40 | 2.22 | 1.85 | 2.11 | 1.50 | 2.22 | 1.85 |
| 2023 | -0.14 | 0.75 | 0.36 | 0.50 | -0.13 | 0.75 | 0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.54

- Top 1% of name-days: 51% of the gross P&L (10% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 1.61 (return a year 2.46% against 2.41%).
- Against the market: long side 1.13% a year (Sharpe 1.32), short side 1.31% (Sharpe 1.48; positive = its names lagged the market); long share 46%. Raw: long 2.02%, short 0.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 1.04% | 0.77 | 0.35 |
| mid | 27% | 0.65% | 0.48 | 0.34 |
| high | 30% | 0.73% | 0.96 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.161% | 6.7% | 481 |
| W@2014-10-02 | W | 0.108% | 4.5% | 501 |
| BBIO@2019-06-27 | BBIO | 0.104% | 4.3% | 501 |
| MOTV@2021-02-01 | FRGE | 0.093% | 3.9% | 64 |
| SI@2019-11-07 | SI | 0.092% | 3.8% | 314 |
| SNTA@2007-02-06 | MDGL | -0.086% | -3.6% | 501 |
| GSAH@2018-07-30 | VRT | 0.074% | 3.1% | 501 |
| EVA@2015-04-29 | EVA | 0.073% | 3.0% | 378 |
| CTRN@2005-05-18 | CTRN | 0.073% | 3.0% | 501 |
| IMGN@2004-01-02 | IMGN | 0.071% | 3.0% | 210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00051 | 268.1% | -0.1364% | -2.8% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00044 | 259.7% | -0.1149% | -2.4% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00106 | 87.5% | -0.0931% | -1.9% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00095 | 93.9% | 0.0890% | 1.9% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00098 | 82.8% | 0.0810% | 1.7% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00097 | -83.1% | -0.0802% | -1.7% | yes |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00096 | 82.0% | -0.0789% | -1.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00059 | 124.8% | -0.0731% | -1.5% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00100 | 71.8% | 0.0719% | 1.5% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00092 | 75.9% | 0.0700% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.34

- Top 1% of name-days: 39% of the gross P&L (10% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 1.55 (return a year 2.33% against 2.07%).
- Against the market: long side 1.18% a year (Sharpe 1.48), short side 0.91% (Sharpe 1.03; positive = its names lagged the market); long share 56%. Raw: long 2.07%, short 0.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.80% | 0.63 | 0.35 |
| mid | 9% | 0.19% | 0.15 | 0.34 |
| high | 52% | 1.08% | 1.47 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.121% | -5.8% | 501 |
| FRC@2010-12-09 |  | 0.121% | 5.8% | 333 |
| CVNA@2017-04-28 | CVNA | 0.106% | 5.1% | 481 |
| W@2014-10-02 | W | 0.102% | 4.9% | 501 |
| EBIX@2004-01-02 | EBIX | 0.080% | 3.9% | 482 |
| MOTV@2021-02-01 | FRGE | 0.080% | 3.9% | 64 |
| GSAH@2018-07-30 | VRT | 0.079% | 3.8% | 501 |
| WFRD@2021-06-02 | WFRD | -0.075% | -3.6% | 397 |
| CTRN@2005-05-18 | CTRN | 0.070% | 3.4% | 501 |
| FGEN@2014-11-14 | FGEN | -0.068% | -3.3% | 376 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00071 | 268.1% | -0.1904% | -4.6% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00042 | 259.7% | -0.1101% | -2.7% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00075 | 118.4% | -0.0886% | -2.1% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00108 | 81.8% | -0.0885% | -2.1% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00089 | 82.0% | -0.0729% | -1.8% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00087 | -83.1% | -0.0722% | -1.8% | yes |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00102 | 66.3% | 0.0680% | 1.6% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00072 | 93.9% | 0.0676% | 1.6% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00068 | 97.0% | -0.0656% | -1.6% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00083 | -74.6% | -0.0616% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.10 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **1,800**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
