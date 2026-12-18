# r2_xs11_unfiled_news_move__pre2

As (ii), also no 8-K in the two sessions before k (the article is not about a filing just made).

Family XS, catalogue idea XS11; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.42** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.44 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.62 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 142% / 40% / 83% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 0.99 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0095 / 1.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | 1.02% |
| daily turnover | 16.6% |
| cost-model cost a year | 9.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.21% / 0.35% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.56.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.72 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | -0.10 | 0.72 |
| residual Sharpe after momentum and reversal | 0.44 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.85 |
| rank IC x 100 | 0.10 | 0.31 |
| IC t-stat | 0.99 | 2.61 |
| P&L t-stat, gross, unsmoothed | -0.12 | 0.95 |
| Sharpe, gross, best-net half-life | 0.42 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.34 |
| best-net half-life | 5 | 0 |
| style R² | 0.04 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.42 | **0.44** | -0.16 | 0.07 | 0.01 |
| unsmoothed (h0) | -0.10 | -0.11 | 0.07 | 0.09 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.13 | 0.05 | 0.06 | -0.04 | 0.08 | -0.07 | -0.04 | 0.11 | -0.07 | 0.00 | 0.06 | 0.01 | 0.02 | 0.05 | 0.04 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | -0.10 | -7.54% | 6.13% | 48.7% |
| 2 | -0.15 | 0.16 | -1.70% | 3.25% | 25.8% |
| 5 | 0.13 | 0.42 | 1.02% | 2.09% | 16.6% |
| 10 | -0.17 | 0.09 | -1.03% | 1.31% | 10.4% |
| 20 | -0.43 | -0.19 | -2.09% | 0.88% | 7.0% |
| 40 | -0.58 | -0.35 | -2.30% | 0.65% | 5.2% |
| 60 | -0.56 | -0.33 | -2.02% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.18 | 0.15 | 0.12 | 0.05 | 0.02 | 0.06 | 0.05 | -0.07 | -0.08 | -0.20 | -0.19 | -0.16 | -0.19 | -0.11 | 0.04 | -0.01 | -0.04 | -0.04 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.09 | 0.52 | 0.25 | -0.56 | -1.04 | 0.52 | 0.25 |
| 2023 | 0.10 | 0.31 | -0.01 | 0.58 | -0.05 | 0.31 | -0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.42

- Top 1% of name-days: 142% of the gross P&L (40% of the absolute contributions); top 10 names: 83%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 4.75% against 3.35%).
- Against the market: long side 3.21% a year (Sharpe 0.49), short side 0.35% (Sharpe 0.06; positive = its names lagged the market); long share 90%. Raw: long 3.61%, short -0.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 1.78% | 0.43 | 0.19 |
| mid | 132% | 4.42% | 0.92 | 0.29 |
| high | -85% | -2.85% | -0.47 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTIE@2004-01-02 | SAVA | 2.251% | 67.1% | 393 |
| ALNY@2004-05-28 | ALNY | -1.822% | -54.3% | 414 |
| SBNY@2004-03-23 |  | -1.622% | -48.4% | 294 |
| MRTX@2013-07-15 | MRTX | 1.520% | 45.3% | 345 |
| QTWO@2014-03-20 | QTWO | 1.286% | 38.4% | 246 |
| GME@2004-01-02 | GME | 1.247% | 37.2% | 76 |
| ASAN@2020-09-30 | ASAN | -1.110% | -33.1% | 282 |
| SGML@2021-09-13 | SGML | 1.045% | 31.2% | 70 |
| AMC@2013-12-18 | AMC | 0.978% | 29.2% | 229 |
| COUP@2016-10-06 |  | -0.974% | -29.1% | 60 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-03 | ALNY@2004-05-28 | ALNY | -0.07211 | 49.3% | -3.5575% | -53.4% |  |
| 2023-05-15 | AVII@2004-01-02 | SRPT | 0.07621 | 30.8% | 2.3452% | 35.2% |  |
| 2022-12-12 | COUP@2016-10-06 | COUP | -0.07481 | 26.7% | -1.9952% | -29.9% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | 0.03016 | -55.0% | -1.6588% | -24.9% |  |
| 2022-08-17 | PTIE@2004-01-02 | SAVA | 0.05999 | 27.3% | 1.6355% | 24.5% |  |
| 2022-06-13 | MSTR@2004-01-02 | MSTR | 0.05813 | -25.2% | -1.4638% | -22.0% |  |
| 2022-12-07 | MRTX@2013-07-15 | MRTX | -0.04595 | -30.7% | 1.4091% | 21.1% |  |
| 2022-06-06 | QTWO@2014-03-20 | QTWO | -0.07876 | -16.3% | 1.2857% | 19.3% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.01907 | 65.7% | -1.2535% | -18.8% |  |
| 2022-03-28 | GME@2004-01-02 | GME | 0.04526 | 24.8% | 1.1212% | 16.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: 216% of the gross P&L (14% of the absolute contributions); top 10 names: -431%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.28% against -1.21%).
- Against the market: long side 3.02% a year (Sharpe 0.35), short side -4.23% (Sharpe -0.45; positive = its names lagged the market); long share -248%. Raw: long 3.31%, short -4.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -33% | 0.40% | 0.07 | 0.16 |
| mid | -411% | 4.97% | 0.70 | 0.23 |
| high | 545% | -6.57% | -0.74 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTIE@2004-01-02 | SAVA | 4.782% | -396.2% | 43 |
| ALNY@2004-05-28 | ALNY | -3.465% | 287.1% | 33 |
| GME@2004-01-02 | GME | 2.464% | -204.2% | 10 |
| ALLO@2018-10-11 | ALLO | -2.292% | 190.0% | 26 |
| VNDA@2006-04-12 | VNDA | -2.106% | 174.5% | 10 |
| MRTX@2013-07-15 | MRTX | 2.025% | -167.8% | 10 |
| HUGO@2004-01-02 | TRQ | 1.919% | -159.1% | 10 |
| SSYS@2004-01-02 | SSYS | 1.858% | -154.0% | 107 |
| QTWO@2014-03-20 | QTWO | 1.386% | -114.8% | 10 |
| LNTH@2015-06-25 | LNTH | -1.376% | 114.1% | 10 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-03 | ALNY@2004-05-28 | ALNY | -0.14543 | 49.3% | -7.1748% | 299.1% |  |
| 2022-12-13 | VNDA@2006-04-12 | VNDA | 0.12538 | -31.1% | -3.9044% | 162.7% |  |
| 2022-06-17 | ALLO@2018-10-11 | ALLO | -0.20750 | 16.3% | -3.3922% | 141.4% |  |
| 2022-08-24 | HUGO@2004-01-02 | TRQ | 0.13302 | 23.8% | 3.1600% | -131.7% |  |
| 2022-06-06 | QTWO@2014-03-20 | QTWO | -0.17918 | -16.3% | 2.9252% | -121.9% |  |
| 2022-12-12 | COUP@2016-10-06 | COUP | -0.10664 | 26.7% | -2.8441% | 118.5% |  |
| 2022-08-17 | PTIE@2004-01-02 | SAVA | 0.09697 | 27.3% | 2.6439% | -110.2% |  |
| 2022-09-19 | FHC@2007-07-09 | VERU | 0.11526 | -18.1% | -2.0906% | 87.1% |  |
| 2022-12-06 | MRTX@2013-07-15 | MRTX | -0.08807 | -22.9% | 2.0158% | -84.0% |  |
| 2023-11-02 | PTIE@2004-01-02 | SAVA | 0.15386 | 12.5% | 1.9205% | -80.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.12 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **1,142**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
