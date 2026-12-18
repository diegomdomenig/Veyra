# r2_fs29_cover_vs_bs_gap__dec_acc

Decrease leg dated by the acceptance rule.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.70 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.58 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 252% / 22% / 115% |
| rank IC (1 session ahead), mean | -0.0044 |
| IC information ratio, annualised | -0.86 |
| IC t-stat (Newey-West, 10 lags) | -2.92 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0066 / 1.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.70 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / -0.60% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.52 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.52 |
| residual Sharpe after momentum and reversal | 0.70 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.55 |
| rank IC x 100 | -0.44 | -0.19 |
| IC t-stat | -2.92 | -1.41 |
| P&L t-stat, gross, unsmoothed | 1.70 | 1.55 |
| Sharpe, gross, best-net half-life | 0.40 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.08 |
| best-net half-life | 20 | 20 |
| style R² | 0.24 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.60 | **0.70** | -0.14 | 0.02 | 0.07 |
| unsmoothed (h0) | 0.58 | 0.64 | -0.12 | 0.03 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.05 | -0.19 | 0.05 | -0.05 | 0.07 | -0.31 | -0.03 | -0.29 | 0.04 | 0.22 | 0.26 | 0.34 | 0.25 | -0.22 | 0.24 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.58 | -0.74% | 2.04% | 16.2% |
| 2 | -0.30 | 0.48 | -0.77% | 1.75% | 13.9% |
| 5 | -0.11 | 0.60 | -0.26% | 1.46% | 11.6% |
| 10 | -0.02 | 0.54 | -0.05% | 0.93% | 7.4% |
| 20 | 0.07 | 0.40 | 0.14% | 0.41% | 3.3% |
| 40 | -0.08 | 0.24 | -0.15% | 0.36% | 2.8% |
| 60 | -0.16 | 0.15 | -0.30% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.44 | -0.43 | -0.41 | -0.47 | -0.47 | -0.48 | -0.48 | -0.44 | -0.41 | -0.47 | -0.43 | -0.50 | -0.45 | -0.54 | -0.57 | -0.62 | -0.60 | -0.63 | -0.63 | -0.64 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.21 | 0.56 | -0.13 | 0.36 | -0.45 | 0.64 | 0.23 |
| 2013 | -0.48 | 0.76 | -0.21 | 0.56 | -0.59 | 0.39 | -0.07 |
| 2014 | -0.36 | -0.41 | -1.33 | -0.48 | -1.58 | -0.96 | -1.40 |
| 2015 | -0.33 | 1.37 | 0.62 | 1.98 | 1.08 | 0.33 | 0.02 |
| 2016 | 0.19 | 0.49 | -0.29 | 1.41 | 0.40 | 2.83 | 2.51 |
| 2017 | -0.30 | 0.89 | -0.04 | 0.16 | -0.89 | 0.06 | -0.33 |
| 2018 | -0.21 | -0.88 | -1.66 | -0.15 | -1.06 | 0.13 | -0.22 |
| 2019 | -0.82 | -0.28 | -1.03 | -0.60 | -1.54 | 0.15 | -0.14 |
| 2020 | 0.17 | 0.55 | 0.02 | 0.75 | 0.08 | -0.95 | -1.23 |
| 2021 | -1.01 | 2.50 | 1.91 | 1.42 | 0.72 | 1.55 | 1.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.60

- Top 1% of name-days: 252% of the gross P&L (22% of the absolute contributions); top 10 names: 115%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.37% against 1.44%).
- Against the market: long side 1.87% a year (Sharpe 0.71), short side -0.43% (Sharpe -0.26; positive = its names lagged the market); long share 130%. Raw: long 9.73%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.03% | 0.02 | 0.30 |
| mid | 54% | 0.78% | 0.47 | 0.33 |
| high | 44% | 0.63% | 0.42 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.250% | 17.3% | 1264 |
| LAKE@2004-01-02 | LAKE | 0.190% | 13.2% | 298 |
| HPQ@2004-01-02 | HPQ | 0.184% | 12.7% | 1090 |
| GMCR@2004-01-02 |  | 0.183% | 12.7% | 884 |
| KFY@2004-01-02 | KFY | 0.165% | 11.4% | 2051 |
| HMST@2012-02-10 | HMST | 0.153% | 10.6% | 991 |
| WRLD@2004-01-02 | WRLD | 0.152% | 10.5% | 1699 |
| AGYS@2004-01-02 | AGYS | 0.138% | 9.6% | 345 |
| DVA@2004-01-02 | DVA | 0.127% | 8.8% | 2053 |
| PLCE@2004-01-02 | PLCE | 0.125% | 8.7% | 1986 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-07-29 | AGYS@2004-01-02 | AGYS | 0.06684 | 20.4% | 1.3645% | 9.5% |  |
| 2020-09-14 | SGMS@2004-01-02 | SGMS | 0.03238 | 39.3% | 1.2733% | 8.8% |  |
| 2020-10-26 | JBL@2004-01-02 | JBL | 0.25213 | -4.5% | -1.1358% | -7.9% |  |
| 2020-10-22 | HMST@2012-02-10 | HMST | 0.29645 | 2.7% | 0.8047% | 5.6% |  |
| 2020-10-28 | JBL@2004-01-02 | JBL | 0.13148 | -5.4% | -0.7121% | -4.9% |  |
| 2012-10-26 | DV@2004-01-02 | DV | 0.02733 | 24.9% | 0.6813% | 4.7% |  |
| 2014-02-06 | GMCR@2004-01-02 | GMCR | 0.02527 | 26.2% | 0.6630% | 4.6% |  |
| 2016-10-28 | SYNA@2004-01-02 | SYNA | 0.02807 | -22.3% | -0.6273% | -4.4% |  |
| 2020-10-29 | JBL@2004-01-02 | JBL | 0.12184 | 4.9% | 0.6013% | 4.2% |  |
| 2021-02-08 | LAKE@2004-01-02 | LAKE | 0.04223 | 13.4% | 0.5647% | 3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: 285% of the gross P&L (24% of the absolute contributions); top 10 names: 122%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.56% against 1.55%).
- Against the market: long side 1.96% a year (Sharpe 0.68), short side -0.42% (Sharpe -0.22; positive = its names lagged the market); long share 127%. Raw: long 9.82%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -30% | -0.47% | -0.27 | 0.29 |
| mid | 53% | 0.83% | 0.43 | 0.33 |
| high | 77% | 1.19% | 0.73 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LAKE@2004-01-02 | LAKE | 0.307% | 19.8% | 258 |
| SGMS@2004-01-02 | SGMS | 0.296% | 19.1% | 1043 |
| HPQ@2004-01-02 | HPQ | 0.223% | 14.4% | 886 |
| BBY@2004-01-02 | BBY | 0.195% | 12.6% | 1614 |
| AGO@2004-04-23 | AGO | 0.162% | 10.5% | 1684 |
| KFY@2004-01-02 | KFY | 0.158% | 10.2% | 1670 |
| LRCX@2004-01-02 | LRCX | 0.146% | 9.4% | 1678 |
| WRLD@2004-01-02 | WRLD | 0.144% | 9.3% | 1346 |
| LOW@2004-01-02 | LOW | 0.135% | 8.7% | 1622 |
| FFIV@2004-01-02 | FFIV | 0.126% | 8.1% | 1684 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | SGMS@2004-01-02 | SGMS | 0.03266 | 39.3% | 1.2845% | 8.3% |  |
| 2020-10-26 | JBL@2004-01-02 | JBL | 0.23640 | -4.5% | -1.0649% | -6.9% |  |
| 2012-10-26 | DV@2004-01-02 | DV | 0.03645 | 24.9% | 0.9086% | 5.9% |  |
| 2020-07-29 | SGMS@2004-01-02 | SGMS | 0.11812 | 7.5% | 0.8839% | 5.7% |  |
| 2020-10-02 | AGO@2004-04-23 | AGO | 0.04868 | 16.4% | 0.7988% | 5.2% |  |
| 2021-02-08 | LAKE@2004-01-02 | LAKE | 0.05254 | 13.4% | 0.7024% | 4.5% |  |
| 2018-02-01 | GES@2004-01-02 | GES | 0.03957 | -17.7% | -0.7022% | -4.5% |  |
| 2012-05-02 | CEVA@2004-01-02 | CEVA | 0.03036 | -22.3% | -0.6762% | -4.4% |  |
| 2020-10-02 | HMST@2012-02-10 | HMST | 0.05212 | 12.4% | 0.6462% | 4.2% |  |
| 2020-10-28 | JBL@2004-01-02 | JBL | 0.11852 | -5.4% | -0.6419% | -4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.46 | -0.31 | -0.37 |

## Trials

Trials in this window, every evaluation counted: **11,720**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
