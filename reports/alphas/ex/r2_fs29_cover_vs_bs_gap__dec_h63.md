# r2_fs29_cover_vs_bs_gap__dec_h63

Decrease leg held 63 sessions.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.79 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.62 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 252% / 21% / 85% |
| rank IC (1 session ahead), mean | -0.0064 |
| IC information ratio, annualised | -1.33 |
| IC t-stat (Newey-West, 10 lags) | -4.39 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.85 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 5.5% |
| cost-model cost a year | 2.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.87% / -0.48% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 49% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.55 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.61 | 0.53 |
| residual Sharpe after momentum and reversal | 0.79 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.56 |
| rank IC x 100 | -0.64 | -0.30 |
| IC t-stat | -4.39 | -2.59 |
| P&L t-stat, gross, unsmoothed | 1.85 | 1.65 |
| Sharpe, gross, best-net half-life | 0.66 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.18 |
| best-net half-life | 2 | 2 |
| style R² | 0.20 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.66 | **0.79** | -0.14 | 0.02 | 0.09 |
| unsmoothed (h0) | 0.61 | 0.73 | -0.13 | 0.01 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | -0.17 | 0.09 | -0.08 | 0.08 | -0.28 | 0.00 | -0.25 | 0.05 | 0.20 | 0.23 | 0.30 | 0.22 | -0.20 | 0.20 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.61 | 0.15% | 0.92% | 7.3% |
| 2 | 0.22 | 0.66 | 0.47% | 0.69% | 5.5% |
| 5 | 0.13 | 0.52 | 0.27% | 0.56% | 4.5% |
| 10 | 0.19 | 0.53 | 0.40% | 0.43% | 3.4% |
| 20 | -0.02 | 0.30 | -0.04% | 0.39% | 3.1% |
| 40 | -0.15 | 0.16 | -0.28% | 0.34% | 2.7% |
| 60 | -0.09 | 0.22 | -0.17% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.64 | -0.63 | -0.61 | -0.60 | -0.59 | -0.59 | -0.61 | -0.61 | -0.65 | -0.62 | -0.65 | -0.64 | -0.64 | -0.67 | -0.70 | -0.66 | -0.68 | -0.68 | -0.67 | -0.64 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.15 | 0.53 | 0.01 | -0.21 | -0.80 | 0.53 | 0.01 |
| 2013 | -0.82 | 0.92 | 0.32 | 0.53 | -0.21 | 0.92 | 0.32 |
| 2014 | -0.79 | -1.13 | -1.75 | -0.55 | -1.30 | -1.13 | -1.75 |
| 2015 | -1.00 | 0.75 | 0.32 | 0.55 | 0.02 | 0.75 | 0.32 |
| 2016 | -0.28 | 2.49 | 2.04 | 2.42 | 1.87 | 2.49 | 2.04 |
| 2017 | -0.66 | 0.71 | 0.15 | 0.56 | -0.12 | 0.71 | 0.15 |
| 2018 | -0.31 | 0.06 | -0.40 | -0.09 | -0.67 | 0.06 | -0.40 |
| 2019 | -0.41 | 0.31 | -0.11 | 0.43 | -0.10 | 0.31 | -0.11 |
| 2020 | 0.16 | 0.14 | -0.18 | 0.36 | -0.03 | 0.14 | -0.18 |
| 2021 | -1.15 | 1.83 | 1.44 | 1.89 | 1.40 | 1.83 | 1.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.66

- Top 1% of name-days: 252% of the gross P&L (21% of the absolute contributions); top 10 names: 85%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.29% against 1.41%).
- Against the market: long side 1.87% a year (Sharpe 0.78), short side -0.48% (Sharpe -0.33; positive = its names lagged the market); long share 134%. Raw: long 9.74%, short -8.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.18% | -0.14 | 0.30 |
| mid | 71% | 1.00% | 0.69 | 0.33 |
| high | 42% | 0.58% | 0.44 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.205% | 14.6% | 1515 |
| AGO@2004-04-23 | AGO | 0.137% | 9.7% | 2441 |
| WRLD@2004-01-02 | WRLD | 0.136% | 9.7% | 2073 |
| LOW@2004-01-02 | LOW | 0.121% | 8.6% | 2388 |
| PANL@2004-01-02 | OLED | 0.113% | 8.0% | 1984 |
| GMCR@2004-01-02 |  | 0.106% | 7.5% | 1032 |
| DVA@2004-01-02 | DVA | 0.101% | 7.2% | 2437 |
| JBL@2004-01-02 | JBL | 0.096% | 6.8% | 2292 |
| ROLL@2005-08-10 | ROLL | 0.095% | 6.8% | 1904 |
| MYGN@2004-01-02 | MYGN | 0.091% | 6.5% | 2420 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | SGMS@2004-01-02 | SGMS | 0.03034 | 39.3% | 1.1933% | 8.5% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00624 | 91.1% | 0.5680% | 4.0% |  |
| 2020-10-02 | AGO@2004-04-23 | AGO | 0.03185 | 16.4% | 0.5225% | 3.7% |  |
| 2020-09-15 | SGMS@2004-01-02 | SGMS | 0.03027 | 14.7% | 0.4444% | 3.2% |  |
| 2020-10-02 | HMST@2012-02-10 | HMST | 0.03363 | 12.4% | 0.4170% | 3.0% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00560 | 71.9% | 0.4031% | 2.9% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | 0.00680 | 58.3% | 0.3959% | 2.8% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00576 | 62.1% | 0.3576% | 2.5% |  |
| 2021-01-27 | WRLD@2004-01-02 | WRLD | 0.01083 | 31.5% | 0.3411% | 2.4% |  |
| 2020-07-29 | AGYS@2004-01-02 | AGYS | 0.01646 | 20.4% | 0.3361% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.61

- Top 1% of name-days: 270% of the gross P&L (21% of the absolute contributions); top 10 names: 92%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.19% against 1.32%).
- Against the market: long side 1.85% a year (Sharpe 0.77), short side -0.53% (Sharpe -0.36; positive = its names lagged the market); long share 140%. Raw: long 9.71%, short -8.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | -0.37% | -0.27 | 0.30 |
| mid | 84% | 1.11% | 0.74 | 0.33 |
| high | 44% | 0.58% | 0.43 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.242% | 18.3% | 1464 |
| WRLD@2004-01-02 | WRLD | 0.133% | 10.1% | 2013 |
| LOW@2004-01-02 | LOW | 0.128% | 9.7% | 2333 |
| PANL@2004-01-02 | OLED | 0.109% | 8.3% | 1943 |
| JBL@2004-01-02 | JBL | 0.106% | 8.0% | 2247 |
| GMCR@2004-01-02 |  | 0.103% | 7.8% | 1016 |
| DVA@2004-01-02 | DVA | 0.102% | 7.7% | 2368 |
| USNA@2004-01-02 | USNA | 0.101% | 7.7% | 2339 |
| KFY@2004-01-02 | KFY | 0.100% | 7.6% | 2369 |
| HPQ@2004-01-02 | HPQ | 0.096% | 7.3% | 1280 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | SGMS@2004-01-02 | SGMS | 0.03254 | 39.3% | 1.2797% | 9.7% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00627 | 91.1% | 0.5709% | 4.3% |  |
| 2020-10-02 | AGO@2004-04-23 | AGO | 0.03185 | 16.4% | 0.5227% | 4.0% |  |
| 2020-09-15 | SGMS@2004-01-02 | SGMS | 0.03242 | 14.7% | 0.4760% | 3.6% |  |
| 2020-10-02 | HMST@2012-02-10 | HMST | 0.03364 | 12.4% | 0.4171% | 3.2% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | 0.00706 | 58.3% | 0.4115% | 3.1% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00556 | 71.9% | 0.3998% | 3.0% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00630 | 62.1% | 0.3910% | 3.0% |  |
| 2021-01-27 | WRLD@2004-01-02 | WRLD | 0.01114 | 31.5% | 0.3509% | 2.7% |  |
| 2020-07-29 | AGYS@2004-01-02 | AGYS | 0.01696 | 20.4% | 0.3461% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.59 | -0.59 | -0.62 |

## Trials

Trials in this window, every evaluation counted: **11,440**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
