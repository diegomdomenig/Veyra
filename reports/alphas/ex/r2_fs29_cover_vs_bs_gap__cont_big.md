# r2_fs29_cover_vs_bs_gap__cont_big

__dec_cont in the more liquid half (63-session dollar volume) only.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.77 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 137% / 25% / 101% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -1.06 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | 0.0079 / 1.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.64% / -0.62% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 16% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.53 |
| residual Sharpe after momentum and reversal | 0.77 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.56 |
| rank IC x 100 | -0.20 | -0.09 |
| IC t-stat | -1.06 | -0.50 |
| P&L t-stat, gross, unsmoothed | 2.12 | 1.66 |
| Sharpe, gross, best-net half-life | 0.44 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.77** | -0.19 | -0.01 | 0.05 |
| unsmoothed (h0) | 0.65 | 0.77 | -0.19 | -0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.06 | -0.17 | 0.01 | 0.01 | -0.03 | -0.32 | -0.01 | -0.31 | 0.04 | 0.24 | 0.26 | 0.31 | 0.25 | -0.27 | 0.24 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.65 | -0.09% | 2.29% | 18.2% |
| 2 | -0.15 | 0.46 | -0.54% | 1.95% | 15.5% |
| 5 | -0.07 | 0.49 | -0.23% | 1.60% | 12.7% |
| 10 | 0.06 | 0.51 | 0.17% | 1.06% | 8.4% |
| 20 | 0.08 | 0.35 | 0.22% | 0.47% | 3.7% |
| 40 | 0.16 | 0.42 | 0.41% | 0.40% | 3.1% |
| 60 | 0.18 | 0.44 | 0.43% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.29 | -0.26 | -0.29 | -0.27 | -0.20 | -0.14 | -0.14 | -0.16 | -0.19 | -0.20 | -0.11 | -0.10 | -0.13 | -0.13 | -0.37 | -0.31 | -0.17 | -0.22 | -0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.08 | -0.20 | -0.88 | -0.20 | -0.88 | 0.89 | 0.63 |
| 2013 | -0.20 | 1.39 | 0.60 | 1.39 | 0.60 | 2.58 | 2.26 |
| 2014 | -0.06 | 1.00 | 0.14 | 1.00 | 0.14 | -0.23 | -0.54 |
| 2015 | -0.11 | 0.56 | -0.17 | 0.56 | -0.17 | 0.38 | 0.13 |
| 2016 | 0.47 | 1.40 | 0.59 | 1.40 | 0.59 | 1.51 | 1.26 |
| 2017 | 0.33 | 0.68 | -0.13 | 0.68 | -0.13 | -0.69 | -0.96 |
| 2018 | -0.39 | -1.93 | -2.68 | -1.93 | -2.68 | -0.01 | -0.31 |
| 2019 | -1.06 | -0.10 | -0.89 | -0.10 | -0.89 | 0.83 | 0.57 |
| 2020 | 1.27 | 1.01 | 0.53 | 1.01 | 0.53 | -1.60 | -1.83 |
| 2021 | -1.05 | 2.03 | 1.52 | 2.03 | 1.52 | 1.47 | 1.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: 137% of the gross P&L (25% of the absolute contributions); top 10 names: 101%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.58% against 2.45%).
- Against the market: long side 1.95% a year (Sharpe 0.51), short side 0.47% (Sharpe 0.15; positive = its names lagged the market); long share 80%. Raw: long 9.31%, short -6.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | -13% | -0.32% | -0.14 | 0.31 |
| high | 113% | 2.77% | 0.86 | 0.68 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LOW@2004-01-02 | LOW | 0.402% | 16.4% | 1612 |
| KMX@2004-01-02 | KMX | 0.387% | 15.8% | 1505 |
| BBY@2004-01-02 | BBY | 0.383% | 15.6% | 1558 |
| FFIV@2004-01-02 | FFIV | 0.293% | 11.9% | 1681 |
| DVA@2004-01-02 | DVA | 0.280% | 11.4% | 1672 |
| JBL@2004-01-02 | JBL | 0.277% | 11.3% | 1527 |
| FCN@2004-01-02 | FCN | -0.261% | -10.6% | 335 |
| URI@2004-01-02 | URI | 0.253% | 10.3% | 1636 |
| ORCL@2004-01-02 | ORCL | 0.250% | 10.2% | 1621 |
| LRCX@2004-01-02 | LRCX | 0.214% | 8.7% | 1671 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.01384 | 134.8% | -1.8663% | -7.6% |  |
| 2018-01-30 | SMG@2004-01-02 | SMG | 0.12890 | -14.2% | -1.8294% | -7.5% |  |
| 2021-01-19 | KMX@2004-01-02 | KMX | 0.17066 | 9.4% | 1.6018% | 6.5% |  |
| 2021-01-27 | LOW@2004-01-02 | LOW | 0.33784 | -3.4% | -1.1650% | -4.8% |  |
| 2020-01-31 | PLCE@2004-01-02 | PLCE | 0.19452 | -5.5% | -1.0777% | -4.4% |  |
| 2020-02-03 | PLCE@2004-01-02 | PLCE | 0.18748 | 5.6% | 1.0557% | 4.3% |  |
| 2021-01-27 | HD@2004-01-02 | HD | -0.33784 | -3.0% | 1.0221% | 4.2% |  |
| 2020-10-28 | JBL@2004-01-02 | JBL | 0.18788 | -5.4% | -1.0176% | -4.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01098 | 92.7% | -1.0175% | -4.2% |  |
| 2012-10-26 | DV@2004-01-02 | DV | 0.04016 | 24.9% | 1.0010% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.12 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **12,448**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
