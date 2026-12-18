# r2_pm33_hi52_recency__xnear_w504_px

__xnear on the 504-session price-only closing high.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 13% / 2% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 3.50 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 3.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.70 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.91% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.81% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.64 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.89 | 0.64 |
| residual Sharpe after momentum and reversal | 0.65 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.58 |
| rank IC x 100 | 0.37 | 0.30 |
| IC t-stat | 3.50 | 2.32 |
| P&L t-stat, gross, unsmoothed | 2.70 | 2.01 |
| Sharpe, gross, best-net half-life | 0.86 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.39 |
| best-net half-life | 2 | 2 |
| style R² | 0.49 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.89 | **0.65** | 0.22 | 0.10 | 0.32 |
| unsmoothed (h0) | 0.89 | 0.65 | 0.22 | 0.10 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.15 | 0.32 | -0.06 | -0.05 | 0.22 | 0.53 | -0.18 | 0.49 | -0.14 | -0.28 | -0.23 | -0.25 | -0.25 | 0.30 | 0.49 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.38 | 0.89 | 0.72% | 0.70% | 5.6% |
| 2 | 0.49 | 0.86 | 0.91% | 0.44% | 3.5% |
| 5 | 0.47 | 0.81 | 0.86% | 0.38% | 3.0% |
| 10 | 0.40 | 0.73 | 0.74% | 0.34% | 2.7% |
| 20 | 0.30 | 0.61 | 0.54% | 0.31% | 2.5% |
| 40 | 0.23 | 0.53 | 0.43% | 0.29% | 2.3% |
| 60 | 0.22 | 0.51 | 0.42% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.37 | 0.36 | 0.35 | 0.35 | 0.35 | 0.34 | 0.32 | 0.31 | 0.32 | 0.32 | 0.31 | 0.31 | 0.30 | 0.30 | 0.29 | 0.29 | 0.29 | 0.28 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.35 | -0.36 | 0.35 | -0.36 | 0.31 | -0.22 |
| 2013 | 0.20 | 0.16 | -0.70 | 0.16 | -0.70 | 0.30 | -0.31 |
| 2014 | 0.15 | 0.35 | -0.33 | 0.35 | -0.33 | 0.32 | -0.16 |
| 2015 | 0.95 | 1.57 | 1.02 | 1.57 | 1.02 | 1.53 | 1.12 |
| 2016 | -0.37 | -0.57 | -0.97 | -0.57 | -0.97 | -0.57 | -0.88 |
| 2017 | 0.74 | 2.16 | 1.46 | 2.16 | 1.46 | 2.15 | 1.63 |
| 2018 | 0.31 | 0.15 | -0.38 | 0.15 | -0.38 | 0.07 | -0.30 |
| 2019 | 0.24 | -0.34 | -0.74 | -0.34 | -0.74 | -0.35 | -0.66 |
| 2020 | 0.68 | 2.56 | 2.12 | 2.56 | 2.12 | 2.43 | 2.09 |
| 2021 | 0.77 | 1.89 | 1.52 | 1.89 | 1.52 | 2.00 | 1.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.89

- Top 1% of name-days: 67% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.57% against 1.67%).
- Against the market: long side 0.82% a year (Sharpe 0.86), short side 0.84% (Sharpe 0.61; positive = its names lagged the market); long share 49%. Raw: long 8.69%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.36% | 0.43 | 0.36 |
| mid | 47% | 0.78% | 0.80 | 0.33 |
| high | 32% | 0.53% | 0.60 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | -0.042% | -2.5% | 1383 |
| WLL@2004-01-02 | WLL | -0.040% | -2.4% | 2077 |
| MGNX@2013-10-10 | MGNX | 0.032% | 1.9% | 1662 |
| VVUS@2004-01-02 | VVUS | -0.030% | -1.8% | 627 |
| WTW@2004-01-02 | WW | 0.028% | 1.7% | 2411 |
| PBYI@2012-10-19 | PBYI | 0.027% | 1.6% | 1842 |
| CWEI@2004-01-02 |  | 0.027% | 1.6% | 1340 |
| AXSM@2015-11-19 | AXSM | 0.027% | 1.6% | 695 |
| TGI@2004-01-02 | TGI | 0.026% | 1.6% | 2517 |
| SGY@2004-01-02 | SGY | -0.026% | -1.6% | 1027 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00166 | 172.2% | -0.2864% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00132 | 171.6% | 0.2272% | 1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00059 | 295.4% | 0.1737% | 1.0% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00192 | 77.5% | -0.1491% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00060 | 230.9% | 0.1379% | 0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00083 | 146.0% | 0.1214% | 0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00079 | 140.1% | 0.1108% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00115 | 95.1% | 0.1093% | 0.7% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00120 | 89.7% | 0.1073% | 0.6% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00144 | 74.6% | 0.1071% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.39 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **28,730**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
