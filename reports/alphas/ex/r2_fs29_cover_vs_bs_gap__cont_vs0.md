# r2_fs29_cover_vs_bs_gap__cont_vs0

__dec_cont against unchanged counts only: 1 for continuing buybacks, 0 for filers with |X| < 0.03%, other names out.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.88 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.74 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 146% / 17% / 69% |
| rank IC (1 session ahead), mean | -0.0033 |
| IC information ratio, annualised | -0.62 |
| IC t-stat (Newey-West, 10 lags) | -2.03 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 86% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.29 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.86% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.81% / -0.12% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 16% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.69 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.74 | 0.60 |
| residual Sharpe after momentum and reversal | 0.88 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.73 |
| rank IC x 100 | -0.33 | -0.05 |
| IC t-stat | -2.03 | -0.26 |
| P&L t-stat, gross, unsmoothed | 2.29 | 1.91 |
| Sharpe, gross, best-net half-life | 0.80 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.39 |
| best-net half-life | 20 | 20 |
| style R² | 0.13 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.80 | **0.88** | -0.12 | 0.03 | 0.06 |
| unsmoothed (h0) | 0.74 | 0.78 | -0.11 | 0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.06 | -0.12 | 0.02 | -0.04 | 0.05 | -0.23 | -0.06 | -0.18 | 0.02 | 0.16 | 0.22 | 0.22 | 0.18 | -0.15 | 0.13 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.74 | -0.06% | 2.29% | 18.2% |
| 2 | -0.09 | 0.60 | -0.27% | 1.91% | 15.2% |
| 5 | 0.12 | 0.77 | 0.33% | 1.62% | 12.9% |
| 10 | 0.23 | 0.78 | 0.55% | 1.04% | 8.3% |
| 20 | 0.40 | 0.80 | 0.86% | 0.61% | 4.8% |
| 40 | 0.29 | 0.67 | 0.57% | 0.49% | 3.9% |
| 60 | 0.19 | 0.53 | 0.36% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.33 | -0.29 | -0.28 | -0.35 | -0.37 | -0.34 | -0.24 | -0.22 | -0.18 | -0.17 | -0.22 | -0.26 | -0.30 | -0.35 | -0.38 | -0.34 | -0.38 | -0.38 | -0.31 | -0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | 0.15 | -0.29 | 2.00 | 1.35 | 0.15 | -0.29 |
| 2013 | 0.08 | 1.65 | 1.19 | 0.93 | 0.10 | 1.65 | 1.19 |
| 2014 | -0.29 | -0.41 | -0.90 | 0.31 | -0.59 | -0.41 | -0.90 |
| 2015 | -0.71 | 1.01 | 0.65 | 1.45 | 0.69 | 1.01 | 0.65 |
| 2016 | 0.01 | 2.59 | 2.19 | 0.98 | 0.24 | 2.59 | 2.19 |
| 2017 | 0.02 | 1.06 | 0.58 | 0.54 | -0.40 | 1.06 | 0.58 |
| 2018 | -0.37 | -0.08 | -0.52 | -0.64 | -1.48 | -0.08 | -0.52 |
| 2019 | -1.25 | -0.14 | -0.50 | -2.10 | -2.92 | -0.14 | -0.50 |
| 2020 | 0.05 | 0.18 | -0.16 | 1.12 | 0.55 | 0.18 | -0.16 |
| 2021 | -0.56 | 2.10 | 1.73 | 1.95 | 1.15 | 2.10 | 1.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.80

- Top 1% of name-days: 146% of the gross P&L (17% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.56% against 1.71%).
- Against the market: long side 1.81% a year (Sharpe 0.73), short side -0.12% (Sharpe -0.07; positive = its names lagged the market); long share 107%. Raw: long 9.69%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.03% | 0.02 | 0.31 |
| mid | 47% | 0.81% | 0.54 | 0.33 |
| high | 51% | 0.88% | 0.59 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AGO@2004-04-23 | AGO | 0.248% | 14.5% | 2058 |
| HMST@2012-02-10 | HMST | 0.192% | 11.2% | 935 |
| LRCX@2004-01-02 | LRCX | 0.166% | 9.7% | 704 |
| JBL@2004-01-02 | JBL | 0.134% | 7.9% | 1724 |
| PRI@2010-04-01 | PRI | 0.119% | 6.9% | 956 |
| TNET@2014-03-27 | TNET | 0.109% | 6.4% | 760 |
| UAG@2004-01-02 | PAG | -0.104% | -6.1% | 2338 |
| LOW@2004-01-02 | LOW | 0.103% | 6.0% | 1968 |
| ETSY@2015-04-16 | ETSY | 0.103% | 6.0% | 164 |
| GMCR@2004-01-02 |  | 0.102% | 6.0% | 465 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-02 | AGO@2004-04-23 | AGO | 0.05092 | 16.4% | 0.8356% | 4.9% |  |
| 2020-10-02 | HMST@2012-02-10 | HMST | 0.05580 | 12.4% | 0.6919% | 4.0% |  |
| 2020-10-29 | FCN@2004-01-02 | FCN | 0.04687 | -11.8% | -0.5516% | -3.2% |  |
| 2013-08-15 | VLTR@2004-07-29 | VLTR | 0.00997 | 54.8% | 0.5464% | 3.2% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | 0.00972 | 46.9% | 0.4556% | 2.7% |  |
| 2020-10-27 | AGO@2004-04-23 | AGO | 0.05239 | -8.6% | -0.4518% | -2.6% |  |
| 2020-03-13 | AVYA@2018-01-17 | AVYA | 0.01098 | 39.2% | 0.4304% | 2.5% |  |
| 2020-10-05 | AGO@2004-04-23 | AGO | 0.05128 | 8.1% | 0.4177% | 2.4% |  |
| 2020-07-29 | AGYS@2004-01-02 | AGYS | 0.02034 | 20.4% | 0.4152% | 2.4% |  |
| 2020-11-09 | AGO@2004-04-23 | AGO | 0.02587 | 14.9% | 0.3859% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: 149% of the gross P&L (22% of the absolute contributions); top 10 names: 82%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.37% against 2.48%).
- Against the market: long side 2.23% a year (Sharpe 0.61), short side 0.23% (Sharpe 0.09; positive = its names lagged the market); long share 91%. Raw: long 10.08%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.06% | 0.02 | 0.31 |
| mid | 40% | 1.00% | 0.41 | 0.33 |
| high | 57% | 1.42% | 0.64 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AGO@2004-04-23 | AGO | 0.348% | 14.0% | 1346 |
| KFY@2004-01-02 | KFY | 0.225% | 9.1% | 828 |
| UNFI@2004-01-02 | UNFI | 0.224% | 9.0% | 995 |
| WRLD@2004-01-02 | WRLD | 0.216% | 8.7% | 588 |
| CTRN@2005-05-18 | CTRN | 0.195% | 7.8% | 1013 |
| FFIV@2004-01-02 | FFIV | 0.183% | 7.4% | 1092 |
| OCZ@2010-04-23 | OCZ | 0.174% | 7.0% | 84 |
| FIC@2004-01-02 | FICO | 0.163% | 6.6% | 763 |
| DVA@2004-01-02 | DVA | 0.155% | 6.3% | 1203 |
| LOW@2004-01-02 | LOW | 0.153% | 6.2% | 1105 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-02 | AGO@2004-04-23 | AGO | 0.12914 | 16.4% | 2.1189% | 8.5% |  |
| 2020-10-02 | HMST@2012-02-10 | HMST | 0.14218 | 12.4% | 1.7631% | 7.1% |  |
| 2020-10-26 | JBL@2004-01-02 | JBL | 0.35646 | -4.5% | -1.6058% | -6.5% |  |
| 2012-10-26 | DV@2004-01-02 | DV | 0.05877 | 24.9% | 1.4650% | 5.9% |  |
| 2020-01-31 | PLCE@2004-01-02 | PLCE | 0.23051 | -5.5% | -1.2772% | -5.2% |  |
| 2020-10-05 | AGO@2004-04-23 | AGO | 0.12583 | 8.1% | 1.0248% | 4.1% |  |
| 2020-02-03 | PLCE@2004-01-02 | PLCE | 0.16124 | 5.6% | 0.9079% | 3.7% |  |
| 2020-10-28 | JBL@2004-01-02 | JBL | 0.16665 | -5.4% | -0.9025% | -3.6% |  |
| 2020-07-15 | AGYS@2004-01-02 | AGYS | 0.18147 | 5.0% | 0.9020% | 3.6% |  |
| 2020-02-05 | PLCE@2004-01-02 | PLCE | 0.14371 | 6.2% | 0.8892% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.48 | -0.36 |

## Trials

Trials in this window, every evaluation counted: **12,532**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
