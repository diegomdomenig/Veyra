# r2_nw8_soft_news_reversal__listonly

Minus z[k] where the only coverage of k was a LIST article (a movers list, a wrap or a 6+ ticker item), |z[k]| >= 1, decayed over k+1 .. k+5, gated.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.33** |
| Sharpe, gross, unsmoothed | -0.33 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.11 / -0.63 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.38 / -0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 25% / -22% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.85 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.03 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 8.7% |
| cost-model cost a year | 3.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.71% / 1.63% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.40 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.33 | -0.38 |
| residual Sharpe after momentum and reversal | 0.11 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.43 |
| rank IC x 100 | -0.05 | 0.00 |
| IC t-stat | -0.85 | 0.07 |
| P&L t-stat, gross, unsmoothed | -1.03 | -1.26 |
| Sharpe, gross, best-net half-life | 0.33 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | 0.07 |
| best-net half-life | 20 | 40 |
| style R² | 0.21 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.33 | **0.11** | -0.11 | 0.28 | 0.17 |
| unsmoothed (h0) | -0.33 | -0.63 | 0.04 | 0.67 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.19 | 0.00 | -0.03 | 0.02 | 0.17 | -0.17 | -0.36 | -0.04 | -0.15 | 0.02 | 0.17 | 0.14 | 0.13 | 0.02 | 0.21 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.70 | -0.33 | -13.24% | 10.41% | 82.6% |
| 2 | -0.89 | 0.05 | -4.84% | 4.84% | 38.4% |
| 5 | -0.50 | 0.24 | -2.06% | 2.79% | 22.2% |
| 10 | -0.29 | 0.31 | -0.96% | 1.74% | 13.8% |
| 20 | -0.15 | 0.33 | -0.43% | 1.10% | 8.7% |
| 40 | -0.17 | 0.23 | -0.43% | 0.77% | 6.1% |
| 60 | -0.20 | 0.16 | -0.50% | 0.66% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | 0.05 | 0.00 | 0.07 | 0.05 | 0.03 | 0.06 | 0.06 | -0.00 | 0.04 | 0.08 | 0.10 | 0.05 | 0.03 | 0.08 | 0.07 | 0.01 | 0.02 | -0.02 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | -0.79 | -1.31 | -1.45 | -2.85 | -0.79 | -1.31 |
| 2013 | -0.18 | 0.90 | 0.43 | -0.46 | -2.02 | 0.90 | 0.43 |
| 2014 | 0.02 | -0.56 | -1.02 | -1.52 | -2.67 | -0.56 | -1.02 |
| 2015 | -0.01 | 0.10 | -0.37 | 0.40 | -0.92 | 0.10 | -0.37 |
| 2016 | -0.07 | 0.60 | 0.07 | -0.74 | -2.25 | 0.60 | 0.07 |
| 2017 | -0.07 | 0.25 | -0.32 | -0.85 | -2.51 | 0.25 | -0.32 |
| 2018 | 0.20 | 1.67 | 0.88 | 1.39 | -0.31 | 1.67 | 0.88 |
| 2019 | -0.26 | 0.32 | -0.10 | -1.10 | -2.77 | 0.32 | -0.10 |
| 2020 | -0.19 | 0.36 | 0.01 | 0.58 | -0.57 | 0.36 | 0.01 |
| 2021 | 0.09 | 0.84 | 0.31 | 0.38 | -0.72 | 0.84 | 0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.33

- Top 1% of name-days: 57% of the gross P&L (25% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.99% against 0.92%).
- Against the market: long side -0.71% a year (Sharpe -0.28), short side 1.63% (Sharpe 0.70; positive = its names lagged the market); long share -78%. Raw: long 7.15%, short -6.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.28% | 0.19 | 0.23 |
| mid | 16% | 0.15% | 0.09 | 0.30 |
| high | 53% | 0.49% | 0.33 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IFRX@2017-11-08 | IFRX | 0.198% | 21.6% | 20 |
| NLNK@2011-11-11 | NLNK | -0.182% | -19.8% | 1047 |
| CLF@2004-01-02 | CLF | -0.117% | -12.8% | 2122 |
| CLVS@2011-11-16 | CLVS | 0.115% | 12.5% | 1787 |
| ESPR@2013-06-26 | ESPR | -0.099% | -10.8% | 1762 |
| OSG@2004-01-02 | OSG | -0.093% | -10.1% | 210 |
| ITMN@2004-01-02 |  | -0.089% | -9.7% | 691 |
| TNDM@2013-11-14 | TNDM | -0.080% | -8.7% | 903 |
| ARIA@2004-01-02 |  | 0.075% | 8.2% | 1242 |
| INSY@2013-05-02 | INSY | 0.069% | 7.5% | 1143 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.02315 | -91.8% | 2.1248% | 23.2% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00497 | 170.8% | -0.8482% | -9.3% |  |
| 2013-01-11 | DNDN@2004-01-02 | DNDN | -0.03974 | 21.0% | -0.8338% | -9.1% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.01690 | 47.2% | -0.7969% | -8.7% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.01147 | -62.2% | -0.7129% | -7.8% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00945 | 74.1% | -0.7008% | -7.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00669 | 85.3% | -0.5706% | -6.2% |  |
| 2014-03-07 | NLNK@2011-11-11 | NLNK | 0.03193 | -16.2% | -0.5174% | -5.7% |  |
| 2015-05-15 | NYLD@2013-07-17 | NYLD | -0.01044 | -48.8% | 0.5096% | 5.6% |  |
| 2014-02-07 | RXII@2008-03-12 | GALE | 0.03243 | 15.5% | 0.5013% | 5.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.33

- Top 1% of name-days: 106% of the gross P&L (16% of the absolute contributions); top 10 names: 82%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -1.85% against -2.58%).
- Against the market: long side -5.47% a year (Sharpe -0.88), short side 2.88% (Sharpe 0.48; positive = its names lagged the market); long share 211%. Raw: long 2.46%, short -5.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | -2.46% | -0.50 | 0.21 |
| mid | 31% | -0.79% | -0.18 | 0.28 |
| high | -26% | 0.66% | 0.16 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVN@2004-01-02 | AVNR | -0.592% | 22.9% | 11 |
| OSG@2004-01-02 | OSG | -0.516% | 20.0% | 13 |
| KRYS@2017-09-20 | KRYS | 0.382% | -14.8% | 31 |
| GEB@2004-01-02 | INO | -0.318% | 12.3% | 106 |
| OMER@2009-10-08 | OMER | -0.290% | 11.2% | 159 |
| AER@2006-11-21 | AER | -0.277% | 10.7% | 112 |
| VVUS@2004-01-02 | VVUS | -0.268% | 10.4% | 80 |
| P@2011-06-15 | P | 0.262% | -10.1% | 259 |
| BTE@2006-03-27 | BTE | -0.259% | 10.0% | 36 |
| NLNK@2011-11-11 | NLNK | -0.252% | 9.8% | 81 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.07032 | 85.3% | -5.9993% | 23.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.03650 | 121.7% | 4.4402% | -17.2% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.05014 | -50.7% | -2.5429% | 9.9% |  |
| 2013-12-16 | AER@2006-11-21 | AER | -0.07059 | 33.1% | -2.3332% | 9.0% |  |
| 2012-10-16 | OSG@2004-01-02 | OSG | 0.08224 | -27.3% | -2.2428% | 8.7% |  |
| 2015-03-12 | ACAD@2004-05-27 | ACAD | -0.09858 | -22.2% | 2.1893% | -8.5% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | 0.04224 | 50.6% | 2.1360% | -8.3% |  |
| 2014-11-03 | SAPE@2004-01-02 | SAPE | -0.05081 | 42.0% | -2.1355% | 8.3% |  |
| 2012-04-26 | HGO@2006-07-26 | HUSA | 0.06007 | 35.0% | 2.1025% | -8.1% |  |
| 2016-09-21 | NVAX@2004-01-02 | NVAX | -0.05638 | 32.9% | -1.8537% | 7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.12 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **66,453**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
